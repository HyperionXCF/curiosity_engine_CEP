use std::fs::{self, File};
use std::io::{BufRead, BufReader, Error};
use std::net::{Ipv4Addr, SocketAddr, TcpStream};
use std::process::{Child, Command, Stdio};
use std::sync::{mpsc, Mutex};
use std::thread;
use std::time::{Duration, Instant};
use tauri::{Manager, RunEvent, Url, WebviewUrl, WebviewWindowBuilder};

struct Backend(Mutex<Child>);

impl Backend {
    fn stop(&self) {
        if let Ok(mut child) = self.0.lock() {
            let _ = child.kill();
            let _ = child.wait();
        }
    }
}

impl Drop for Backend {
    fn drop(&mut self) {
        self.stop();
    }
}

fn start_backend(app: &tauri::App) -> Result<(Backend, u16), Box<dyn std::error::Error>> {
    let data = app.path().app_data_dir()?;
    fs::create_dir_all(&data)?;
    let log = data.join("backend.log");
    let runtime = app.path().resource_dir()?.join("desktop-runtime");
    let mut command = Command::new(runtime.join("python.exe"));
    #[cfg(windows)]
    {
        use std::os::windows::process::CommandExt;
        const CREATE_NO_WINDOW: u32 = 0x08000000;
        command.creation_flags(CREATE_NO_WINDOW);
    }
    let mut child = command
        .arg(runtime.join("app").join("desktop.py"))
        .arg(&data)
        .current_dir(&data)
        .stdin(Stdio::null())
        .stdout(Stdio::piped())
        .stderr(File::create(&log)?)
        .spawn()?;
    let stdout = child.stdout.take().expect("backend stdout is piped");
    let backend = Backend(Mutex::new(child));

    let (sender, receiver) = mpsc::channel();
    thread::spawn(move || {
        let mut line = String::new();
        let result = BufReader::new(stdout).read_line(&mut line).map(|_| line);
        let _ = sender.send(result);
    });
    let timeout = Duration::from_secs(20);
    let startup_error = || {
        Error::other(format!(
            "Learning service failed to start. See {}",
            log.display()
        ))
    };
    let line = receiver
        .recv_timeout(timeout)
        .map_err(|_| startup_error())??;
    let port = line.trim().parse::<u16>().map_err(|_| startup_error())?;
    let address = SocketAddr::from((Ipv4Addr::LOCALHOST, port));
    let deadline = Instant::now() + timeout;
    while TcpStream::connect_timeout(&address, Duration::from_millis(200)).is_err() {
        if Instant::now() >= deadline {
            return Err(startup_error().into());
        }
        thread::sleep(Duration::from_millis(50));
    }
    Ok((backend, port))
}

pub(crate) fn run(mut context: tauri::Context<tauri::Wry>) {
    context.config_mut().app.windows[0].create = false;
    let app = tauri::Builder::default()
        .setup(|app| {
            let (backend, port) = start_backend(app)?;
            let url = Url::parse(&format!("http://127.0.0.1:{port}/"))?;
            let origin = url.origin();
            let mut window = app.config().app.windows[0].clone();
            window.url = WebviewUrl::External(url);
            WebviewWindowBuilder::from_config(app, &window)?
                .on_navigation(move |url| url.origin() == origin)
                .build()?;
            app.manage(backend);
            Ok(())
        })
        .build(context)
        .expect("failed to launch CuriosityEngine AI");

    app.run(|handle, event| {
        if let RunEvent::Exit = event {
            handle.state::<Backend>().stop();
        }
    });
}
