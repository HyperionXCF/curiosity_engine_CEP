#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

#[cfg(any(windows, test))]
mod desktop;

fn main() {
    #[cfg(all(windows, not(debug_assertions)))]
    desktop::run(tauri::generate_context!());

    #[cfg(not(all(windows, not(debug_assertions))))]
    tauri::Builder::default()
        .run(tauri::generate_context!())
        .expect("failed to run CuriosityEngine AI");
}
