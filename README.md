<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img src="assets/banner-dark.svg" alt="WellPopoff — Rust, Python, C++/Qt: десктопные приложения, видео и инструменты для OBS Studio" width="100%">
</picture>

## О себе

Делаю набор утилит для повседневного использования: видеоплееры и работа с видео, офлайн-расшифровка речи, плагины и скрипты для OBS Studio, синхронизация файлов. Основной стек — Rust, Python и C++/Qt; приложения для Windows, Linux и macOS.

## Проекты

<!-- PROJECTS:START -->

### Приложения

<table>
<tr>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/V2T/"><img src="assets/projects/V2T.svg" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/V2T/">V2T</a></h3>
    <p>Офлайн-расшифровка видео и аудио в текст и субтитры: Whisper и GigaAM, CUDA/Metal/CPU, 21 язык, GUI и CLI.</p>
    <p><sub>Rust · Windows / Linux / macOS · MIT</sub></p>
    <p><a href="https://wellpopoff.github.io/V2T/">Сайт</a> · <a href="https://github.com/wellpopoff/V2T">Код</a> · <a href="https://github.com/wellpopoff/V2T/releases">Релизы</a></p>
  </td>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/ChatHub/"><img src="assets/projects/ChatHub.png" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/ChatHub/">ChatHub</a></h3>
    <p>Яндекс Телемост и MAX в одном окне: изолированные профили, вкладки, звонки, демонстрация экрана и приватность.</p>
    <p><sub>Python · Qt6 · Linux / Windows / macOS · MIT</sub></p>
    <p><a href="https://wellpopoff.github.io/ChatHub/">Сайт</a> · <a href="https://github.com/wellpopoff/ChatHub">Код</a> · <a href="https://github.com/wellpopoff/ChatHub/releases">Релизы</a></p>
  </td>
</tr>
<tr>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/fs_play/"><img src="assets/projects/fs_play.svg" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/fs_play/">fs_play</a></h3>
    <p>Видеоплеер для Windows на Rust: FFmpeg, аппаратное декодирование D3D11VA, плейлисты, повтор и полноэкранный просмотр.</p>
    <p><sub>Rust · Windows · MIT</sub></p>
    <p><a href="https://wellpopoff.github.io/fs_play/">Сайт</a> · <a href="https://github.com/wellpopoff/fs_play">Код</a> · <a href="https://github.com/wellpopoff/fs_play/releases">Релизы</a></p>
  </td>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/FFPlayer/"><img src="assets/projects/FFPlayer.png" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/FFPlayer/">FFPlayer</a></h3>
    <p>Полноэкранный видеоплеер для Windows 10/11 на Rust с FFmpeg 8.1, иконкой в трее, плейлистом и повтором.</p>
    <p><sub>Rust · Windows · MIT</sub></p>
    <p><a href="https://wellpopoff.github.io/FFPlayer/">Сайт</a> · <a href="https://github.com/wellpopoff/FFPlayer">Код</a> · <a href="https://github.com/wellpopoff/FFPlayer/releases">Релизы</a></p>
  </td>
</tr>
<tr>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/yandex-rclone/"><img src="assets/projects/yandex-rclone.svg" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/yandex-rclone/">yandex-rclone</a></h3>
    <p>Неофициальный клиент Яндекс.Диска через rclone: двусторонняя синхронизация, KDE-плазмоид, трей и публичные ссылки.</p>
    <p><sub>Rust · Python · Linux / Windows / macOS · GPL-2.0-or-later</sub></p>
    <p><a href="https://wellpopoff.github.io/yandex-rclone/">Сайт</a> · <a href="https://github.com/wellpopoff/yandex-rclone">Код</a> · <a href="https://github.com/wellpopoff/yandex-rclone/releases">Релизы</a></p>
  </td>
  <td width="50%" valign="top"></td>
</tr>
</table>

### OBS Studio

<table>
<tr>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/obs-folder-player/"><img src="assets/projects/obs-folder-player.svg" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/obs-folder-player/">obs-folder-player</a></h3>
    <p>Нативный источник OBS Studio для циклического показа изображений и видео из папки: док-панель и переключатель сцен день/ночь.</p>
    <p><sub>C++ · Qt6 · Windows / Linux · GPL-2.0-or-later</sub></p>
    <p><a href="https://wellpopoff.github.io/obs-folder-player/">Сайт</a> · <a href="https://github.com/wellpopoff/obs-folder-player">Код</a> · <a href="https://github.com/wellpopoff/obs-folder-player/releases">Релизы</a></p>
  </td>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/obs-clicker-scene-switcher/"><img src="assets/projects/obs-clicker-scene-switcher.png" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/obs-clicker-scene-switcher/">obs-clicker-scene-switcher</a></h3>
    <p>Переключение сцен OBS Studio кликером-презентером (PageDown / PageUp): Lua-скрипт и Windows-установщик.</p>
    <p><sub>Lua · Python · Windows · MIT</sub></p>
    <p><a href="https://wellpopoff.github.io/obs-clicker-scene-switcher/">Сайт</a> · <a href="https://github.com/wellpopoff/obs-clicker-scene-switcher">Код</a> · <a href="https://github.com/wellpopoff/obs-clicker-scene-switcher/releases">Релизы</a></p>
  </td>
</tr>
</table>

<!-- PROJECTS:END -->

## Технологии

`Rust` · `Python` · `C++/Qt6` · `Lua` · `FFmpeg` · `Qt WebEngine` · `OBS Studio` · `Windows` · `Linux` · `macOS`

---

<sub>Код и документация частично подготовлены с помощью ИИ под управлением и проверкой автора.</sub>

<details>
<summary><strong>English version</strong></summary>

### About

I build a set of utilities for everyday use: video players and video processing, offline speech transcription, OBS Studio plugins and scripts, and file synchronization. Main stack: Rust, Python, and C++/Qt; apps for Windows, Linux, and macOS.

### Projects

<!-- PROJECTS-EN:START -->

### Applications

<table>
<tr>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/V2T/"><img src="assets/projects/V2T.svg" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/V2T/">V2T</a></h3>
    <p>Offline video and audio transcription into text and subtitles: Whisper and GigaAM, CUDA/Metal/CPU, 21 languages, GUI and CLI.</p>
    <p><sub>Rust · Windows / Linux / macOS · MIT</sub></p>
    <p><a href="https://wellpopoff.github.io/V2T/">Website</a> · <a href="https://github.com/wellpopoff/V2T">Code</a> · <a href="https://github.com/wellpopoff/V2T/releases">Releases</a></p>
  </td>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/ChatHub/"><img src="assets/projects/ChatHub.png" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/ChatHub/">ChatHub</a></h3>
    <p>Yandex Telemost and MAX in one window: isolated profiles, tabs, calls, screen sharing, and privacy.</p>
    <p><sub>Python · Qt6 · Linux / Windows / macOS · MIT</sub></p>
    <p><a href="https://wellpopoff.github.io/ChatHub/">Website</a> · <a href="https://github.com/wellpopoff/ChatHub">Code</a> · <a href="https://github.com/wellpopoff/ChatHub/releases">Releases</a></p>
  </td>
</tr>
<tr>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/fs_play/"><img src="assets/projects/fs_play.svg" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/fs_play/">fs_play</a></h3>
    <p>Video player for Windows in Rust: FFmpeg, D3D11VA hardware decoding, playlists, repeat, and fullscreen playback.</p>
    <p><sub>Rust · Windows · MIT</sub></p>
    <p><a href="https://wellpopoff.github.io/fs_play/">Website</a> · <a href="https://github.com/wellpopoff/fs_play">Code</a> · <a href="https://github.com/wellpopoff/fs_play/releases">Releases</a></p>
  </td>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/FFPlayer/"><img src="assets/projects/FFPlayer.png" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/FFPlayer/">FFPlayer</a></h3>
    <p>Fullscreen video player for Windows 10/11 in Rust with FFmpeg 8.1, system tray icon, playlist, and repeat modes.</p>
    <p><sub>Rust · Windows · MIT</sub></p>
    <p><a href="https://wellpopoff.github.io/FFPlayer/">Website</a> · <a href="https://github.com/wellpopoff/FFPlayer">Code</a> · <a href="https://github.com/wellpopoff/FFPlayer/releases">Releases</a></p>
  </td>
</tr>
<tr>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/yandex-rclone/"><img src="assets/projects/yandex-rclone.svg" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/yandex-rclone/">yandex-rclone</a></h3>
    <p>Unofficial Yandex Disk client built on rclone: two-way sync, KDE plasmoid, tray integration, and public links.</p>
    <p><sub>Rust · Python · Linux / Windows / macOS · GPL-2.0-or-later</sub></p>
    <p><a href="https://wellpopoff.github.io/yandex-rclone/">Website</a> · <a href="https://github.com/wellpopoff/yandex-rclone">Code</a> · <a href="https://github.com/wellpopoff/yandex-rclone/releases">Releases</a></p>
  </td>
  <td width="50%" valign="top"></td>
</tr>
</table>

### OBS Studio

<table>
<tr>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/obs-folder-player/"><img src="assets/projects/obs-folder-player.svg" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/obs-folder-player/">obs-folder-player</a></h3>
    <p>Native OBS Studio source that loops images and videos from a folder: dock panel and day/night scene switcher.</p>
    <p><sub>C++ · Qt6 · Windows / Linux · GPL-2.0-or-later</sub></p>
    <p><a href="https://wellpopoff.github.io/obs-folder-player/">Website</a> · <a href="https://github.com/wellpopoff/obs-folder-player">Code</a> · <a href="https://github.com/wellpopoff/obs-folder-player/releases">Releases</a></p>
  </td>
  <td width="50%" valign="top">
    <a href="https://wellpopoff.github.io/obs-clicker-scene-switcher/"><img src="assets/projects/obs-clicker-scene-switcher.png" width="56" height="56" alt=""></a>
    <h3><a href="https://wellpopoff.github.io/obs-clicker-scene-switcher/">obs-clicker-scene-switcher</a></h3>
    <p>Switch OBS Studio scenes with a presentation clicker (PageDown / PageUp): Lua script and Windows installer.</p>
    <p><sub>Lua · Python · Windows · MIT</sub></p>
    <p><a href="https://wellpopoff.github.io/obs-clicker-scene-switcher/">Website</a> · <a href="https://github.com/wellpopoff/obs-clicker-scene-switcher">Code</a> · <a href="https://github.com/wellpopoff/obs-clicker-scene-switcher/releases">Releases</a></p>
  </td>
</tr>
</table>

<!-- PROJECTS-EN:END -->

### Tech

`Rust` · `Python` · `C++/Qt6` · `Lua` · `FFmpeg` · `Qt WebEngine` · `OBS Studio` · `Windows` · `Linux` · `macOS`

---

<sub>Some of the code and documentation was written with the help of AI under the author's direction and review.</sub>

</details>
