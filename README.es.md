<p align="center">
  <img src="assets/app-icon/procraft-1024.png" alt="Icono de ProCraft: un pincel con un degradado de tonos cálidos a fríos sobre un recuadro negro" width="128">
</p>

<h1 align="center">ProCraft para Android</h1>

<p align="center"><a href="README.md">Русский</a> · <b>Español</b> · <a href="https://github.com/artcraft-android/procraft#readme">English (original)</a></p>

<p align="center">
  <b>Aplicación de dibujo de código abierto para tabletas Android, con motor propio en Rust y renderizado por GPU; interfaz en Kotlin/Jetpack Compose.</b><br>
  Pinceles sensibles a la presión, capas con modos de fusión, ajustes, selección y transformación, animación y pintura 3D, todo escrito desde cero.
</p>

<h3 align="center">
  <a href="https://github.com/avsiel/procraft-rus/releases/download/v0.0.8-beta-es/ProCraft-0.0.8-beta-ES-arm64.apk">⬇️ Descargar APK en español</a>
</h3>

<p align="center">
  <a href="https://github.com/avsiel/procraft-rus/releases/download/v0.0.8-beta-ru/ProCraft-0.0.8-beta-RU-arm64.apk">Descargar APK en ruso</a>
</p>

> **Fork no oficial / Неофициальный форк.** Versión de ProCraft en ruso y español para tabletas Android, sin relación con ArtCraft Team. Proyecto original: [artcraft-android/procraft](https://github.com/artcraft-android/procraft). El código fuente se distribuye bajo la licencia MIT o Apache-2.0; se conservan los archivos `LICENSE-MIT`, `LICENSE-APACHE`, `NOTICE` y `ATTRIBUTION.md`.

## Descargas

Necesitas una tableta con **Android 8 (API 26) o superior** y procesador **arm64** (`arm64-v8a`).

| Idioma predeterminado | Descargar | Versión | Paquete |
|---|---|---|---|
| Español | [**APK (ES)**](https://github.com/avsiel/procraft-rus/releases/download/v0.0.8-beta-es/ProCraft-0.0.8-beta-ES-arm64.apk) · [página de la versión](https://github.com/avsiel/procraft-rus/releases/tag/v0.0.8-beta-es) | `0.0.8-beta-es` (código 8014) | `io.github.artcraftandroid.procraft.es` |
| Ruso | [**APK (RU)**](https://github.com/avsiel/procraft-rus/releases/download/v0.0.8-beta-ru/ProCraft-0.0.8-beta-RU-arm64.apk) · [página de la versión](https://github.com/avsiel/procraft-rus/releases/tag/v0.0.8-beta-ru) | `0.0.8-beta-ru` (código 8013) | `io.github.artcraftandroid.procraft.ru` |

Ambos APK pueden instalarse junto a la aplicación oficial y también a la vez, ya que usan paquetes distintos. Están firmados con la clave de depuración de Android (`CN=Android Debug`).

## Instalación

1. Descarga en la tableta el APK de la tabla anterior.
2. Abre el archivo descargado.
3. Si Android lo pide, permite la instalación desde esa fuente.
4. Pulsa **Instalar** y abre ProCraft.

### Actualizaciones con Obtainium

<a href="https://apps.obtainium.imranr.dev/redirect?r=obtainium://add/https://github.com/avsiel/procraft-rus"><img src="https://raw.githubusercontent.com/ImranR98/Obtainium/main/assets/graphics/badge_obtainium.png" alt="Obtener con Obtainium" height="60"></a>

1. Pulsa la insignia de arriba o añade en Obtainium la dirección `https://github.com/avsiel/procraft-rus`.
2. En el campo **Filter APKs by Regular Expression** (filtrar APK por expresión regular), escribe `-ES-` para la versión en español o `-RU-` para la versión en ruso.
3. Si no aparece ninguna versión, activa **Include prereleases** (incluir versiones preliminares).

### Cambiar el idioma

Cada versión trae su idioma activado por defecto. Puedes cambiarlo en la aplicación: **Acciones → Ajustes → Idioma ruso / Idioma español**. El idioma del sistema no se modifica.

<p align="center">
  <img alt="Motor en Rust" src="https://img.shields.io/badge/engine-Rust-lightblue?style=flat&logo=rust&logoColor=white">
  <img alt="Renderizador GPU: wgpu" src="https://img.shields.io/badge/renderer-wgpu-lightblue?style=flat">
  <img alt="Kotlin y Jetpack Compose" src="https://img.shields.io/badge/UI-Kotlin%20%C2%B7%20Jetpack%20Compose-blue?style=flat">
  <img alt="Mínimo: Android 8 (API 26)" src="https://img.shields.io/badge/min-Android%208%20%28API%2026%29-blue?style=flat">
  <img alt="Versión objetivo: Android 16 (API 36)" src="https://img.shields.io/badge/target-Android%2016%20%28API%2036%29-blue?style=flat">
  <img alt="Licencia: MIT OR Apache-2.0" src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue?style=flat">
  <img alt="Estado: beta" src="https://img.shields.io/badge/status-beta-lightblue?style=flat">
</p>

<p align="center">
  <img src="docs/images/demo.webp" alt="«Crepúsculo» pintado en ProCraft desde un lienzo en blanco, al ritmo de una persona: se elige el aerógrafo suave en la biblioteca de pinceles y se ajusta su tamaño; los colores se eligen en el cuadrado «Clásico»; el cielo se rellena de índigo arrastrando el color al lienzo y se pinta con aerógrafo en franjas moradas, magentas, naranjas y doradas; una capa nueva para un resplandor y otra para el sol, un círculo que se ajusta solo y se rellena; se perfilan y rellenan dos cadenas de colinas; se entintan pinos y pájaros; se pintan estrellas con aerógrafo y se hacen brillar con resplandor; se abre el panel de capas con sus siete capas" width="100%">
  <br>
  <sub><b>«Crepúsculo»</b> (Dusk), pintado desde un lienzo en blanco en una Lenovo Legion Tab: la biblioteca de pinceles, el selector de color, las capas, un sol convertido en círculo y rellenado, colinas rellenadas del mismo modo, pinos y estrellas con resplandor. Dura alrededor de 1:20; el <a href="docs/images/demo.mp4">vídeo completo</a> (MP4, 2:21) muestra todos los menús a una velocidad casi real. Cada trazo es un trazo de lápiz con presión, con entrada y salida suaves, reproducido por el <a href="tools/showcase">script de demostración</a>.</sub>
</p>

<br>

<p align="center">
  <img src="docs/images/canvas.jpg" alt="«Crepúsculo» terminado en el lienzo: un cielo que va del índigo oscuro al dorado pasando por morado, magenta y naranja, un sol pálido con un resplandor suave, pájaros, dos cadenas de colinas moradas con pinos oscuros y estrellas; la barra superior con la galería y las herramientas, y la barra lateral con los controles de tamaño y opacidad, deshacer y rehacer" width="100%">
  <br>
  <sub>El lienzo: las herramientas arriba, el tamaño y la opacidad en la barra lateral y toda la pantalla para pintar.</sub>
</p>

<br>

## Pintura

<table>
<tr>
<td width="50%"><img src="docs/images/brushes.jpg" alt="La biblioteca de pinceles sobre «Crepúsculo»: los grupos Bocetos, Entintado, Dibujo, Pintura (elegido), Acuarela, Caligrafía, Aerografía, Pintura en espray, Carboncillos, Texturas y Abstracto, cada uno con su icono, y los pinceles del grupo Pintura con una muestra de trazo"><br><sub>La biblioteca de pinceles: once grupos de pinceles propios, cada uno con una muestra de trazo.</sub></td>
<td width="50%"><img src="docs/images/studio.jpg" alt="El estudio de pinceles con el pincel redondo: las pestañas desde «Trayectoria del trazo» hasta «Acerca del pincel», la pestaña «Forma» con la fuente de forma y el estilo de entrada, y el área de prueba con un garabato con presión"><br><sub>El estudio de pinceles: trayectoria del trazo, estabilización, afinado, forma, grano, renderizado, mezcla húmeda, dinámica de color y más, que se prueban en el área de dibujo.</sub></td>
</tr>
</table>

<br>

## Archivos de pinceles

Puedes importar pinceles desde el gestor de archivos («Abrir con» ProCraft) o desde la biblioteca de pinceles: **+ › Añadir desde archivo**.

| Tipo de archivo | Cómo se procesa | Compatibilidad con motor en plugin |
|---|---|---|
| `.brush`, `.brushset`, `.brushlibrary` | se leen tal cual y conservan todos sus ajustes; se editan en el estudio de pinceles | no es necesaria |
| `.abr` (Photoshop) | las puntas, texturas y dinámicas se convierten en pinceles de ProCraft | todavía no |
| `.gbr`, `.gih`, `.vbr` (GIMP) | las puntas (cada imagen de un pincel animado, la forma de un pincel paramétrico) se convierten en pinceles de ProCraft | todavía no |
| `.kpp`, `.bundle` (Krita) | se convierten en pinceles de ProCraft | plugin **Krita brushes**: pinta igual que Krita y tiene su propio estudio de pinceles de Krita |
| `.sut`, `.sutg` (Clip Studio Paint) | se convierten en pinceles de ProCraft; las texturas guardadas cifradas se importan como su vista previa | todavía no |

<sub>Un pincel creado a partir de un archivo de otra aplicación conserva su aspecto con la fidelidad que permite el motor de ProCraft; un motor en plugin pinta con él igual que esa aplicación. Los plugins están desactivados hasta que los actives en «Ajustes › Plugins».</sub>

<br>

## Capas y color

<table>
<tr>
<td width="50%"><img src="docs/images/layers.jpg" alt="El panel de capas sobre «Crepúsculo»: siete capas con sus miniaturas (estrellas, pinos, las colinas cercanas y lejanas, el sol, su resplandor y el cielo), las letras de sus modos de fusión y las casillas de visibilidad, además del color de fondo"><br><sub>Capas con modos de fusión, opacidad, bloqueo alfa, máscaras de recorte, máscaras y grupos. Las capas que no caben en la GPU se guardan comprimidas, así que las obras con cientos de capas se abren y se pintan con fluidez.</sub></td>
<td width="50%"><img src="docs/images/colour.jpg" alt="El panel de colores en la pestaña «Disco»: un anillo de tono alrededor de un disco de saturación y brillo, los colores actual y anterior, y las pestañas «Clásico», «Armonía», «Valores» y «Paletas»"><br><sub>Color: disco, clásico, armonía, valores (con HEX) y paletas.</sub></td>
</tr>
</table>

<br>

## Ajustes y transformación

<table>
<tr>
<td width="50%"><img src="docs/images/adjust.jpg" alt="Tono, saturación y brillo en el cielo de «Crepúsculo»: con el tono al 40 por ciento, el cielo se vuelve azul arriba y rosa en el horizonte; debajo están los controles de tono, saturación y brillo"><br><sub>Tono, saturación y brillo de la capa del cielo en tiempo real. También equilibrio de color, curvas, mapa de degradado, desenfoques, ruido, enfoque, resplandor, glitch, semitonos, aberración cromática, licuar y clonar, en toda la capa o con pincel.</sub></td>
<td width="50%"><img src="docs/images/transform.jpg" alt="Transformación en modo deformar sobre la capa del sol: una malla con tiradores en las esquinas y la barra con «Libre», «Uniforme», «Distorsionar» y «Deformar», seguidas de «Malla avanzada», «Voltear horizontalmente», «Voltear verticalmente», «Girar 45°», «Ajustar al lienzo», «Bilineal» y «Restablecer»"><br><sub>Transformación: libre, uniforme, distorsión y deformación, con ajuste magnético. Selección: automática, a mano alzada, rectángulo y elipse, con calado.</sub></td>
</tr>
</table>

<br>

## Acciones

<p align="center">
  <img src="docs/images/actions.jpg" alt="El panel «Acciones» en la pestaña «Lienzo» sobre «Crepúsculo»: «Recortar y cambiar tamaño», los interruptores de asistente de animación, asistente de páginas, guía de dibujo y referencia, «Editar guía de dibujo», «Voltear horizontalmente», «Voltear verticalmente» e «Información del lienzo», bajo las pestañas «Añadir», «Lienzo», «Compartir», «Vídeo», «Ajustes» y «Ayuda»" width="100%">
  <br>
  <sub>Acciones: añadir archivos, fotos y texto; el lienzo, sus guías y asistentes; exportar como PNG, JPEG, PSD, PDF, TIFF, GIF o MP4; un time-lapse de cada obra; preferencias y control por gestos.</sub>
</p>

<br>

## Funciones previstas

ProCraft está en fase beta. Este fork es solo para tabletas Android.

| Área | Estado |
|---|---|
| Lienzo: barra superior, barra lateral (tamaño, opacidad, modificador, deshacer, rehacer), pantalla completa, gestos (pellizcar, girar, ajuste rápido, toques con dos y tres dedos, frotar para borrar) | ✅ |
| Motor de pinceles: fuentes de forma y grano, trayectoria del trazo, estabilización, afinado, renderizado y veladuras, mezcla húmeda, dinámica de color, presión e inclinación del lápiz; biblioteca y estudio de pinceles | ✅ |
| Capas: modos de fusión, opacidad, bloqueo alfa, máscaras de recorte, máscaras, grupos, combinar, capa de referencia; las obras grandes se guardan comprimidas fuera de la GPU | ✅ |
| Color: disco, clásico, armonía, valores y paletas; historial; cuentagotas; relleno arrastrando el color al lienzo | ✅ |
| Ajustes, cada uno con su barra de herramientas, en toda la capa o con pincel | ✅ |
| Selección (automática, a mano alzada, formas, calado) y transformación (libre, uniforme, distorsión, deformación, ajuste magnético) | ✅ |
| Formas que se corrigen solas, guías y asistente de dibujo (2D, isométrico, perspectiva, simetría), texto | ✅ |
| Asistentes de animación y de páginas, ventana de referencia | ✅ |
| Galería: pilas, formatos predefinidos de lienzo, importar y compartir (PNG, JPEG, PSD, PDF, TIFF, GIF, MP4), time-lapse | 🚧 casi listo |
| Pintura 3D: modelos OBJ y USDZ, conjuntos de texturas, pintura sobre la malla, luces y entornos | 🚧 |
| Plugins: archivos `.procraft-plugin` que se importan en «Ajustes › Plugins»; cada uno está desactivado hasta que lo actives y no deja rastro al desactivarlo. Filtros (unas líneas de WGSL, en «Ajustes») y WebAssembly aislado que cambia el comportamiento de la aplicación: por ejemplo, «Interfaz», «Desplazamiento del toque» y las herramientas de ColorDrop. Cómo escribir un plugin: [docs/plugins.md](docs/plugins.md) | ✅ |
| Más posibilidades para plugins: botones que modifican la obra (pidiendo permiso antes), paneles propios, selector de color con diseño propio, tipos propios de obras y capas, como capas vectoriales | ✅ |
| Motores de pinceles en plugins: archivos de pinceles para el motor de otra aplicación, con los que el plugin pinta igual que ella, con su propio estudio de pinceles, como Krita brushes (el pincel de píxeles de Krita) | 🚧 |
| Teléfonos: una aplicación aparte, ProCraft Pocket (esta es para tabletas) | ⬜ |

<sub>✅ ya funciona · 🚧 en desarrollo · ⬜ sin empezar · 🚫 no previsto</sub>

<br>

## Compilación

*Un solo comando de Gradle compila toda la aplicación: compila el motor en Rust con [cargo-ndk](https://github.com/bbqsrc/cargo-ndk) y genera los bindings de Kotlin.*

* Clona este repositorio
* Asegúrate de tener al menos 6 GB libres en el disco
* Entra en `android` y ejecuta `./gradlew assembleRelease -Pprocraft.abis=arm64-v8a`, o abre esa carpeta en Android Studio y pulsa Run.
* Aplicación de escritorio (en desarrollo): `cargo run --release -p procraft-desktop` desde la raíz del repositorio.

Dependencias de compilación:

<details>
  <summary>herramientas necesarias</summary>

  ```
      rustup, con los targets aarch64-linux-android y x86_64-linux-android
      cargo install cargo-ndk --version "^4" --locked
      Android SDK (API 37) y NDK 29.0.14206865
      JDK 17 o posterior
  ```
</details>

`cargo test --workspace` ejecuta en el ordenador las pruebas del motor y del renderizador.

| Ruta | Contenido |
|---|---|
| `crates/engine` | documento, pinceles, geometría de los trazos, vista del lienzo (sin GPU) |
| `crates/gpu` | renderizador wgpu: capas, trazos, composición, visualización |
| `crates/core` | lo que comparten las aplicaciones por encima del renderizador: la sesión del lienzo, todos los toques y gestos, el estado de las herramientas (ajustes, transformación, selección, recorte, cambio de color) y cuáles cierra cada botón, la galería, los formatos predefinidos, los degradados, el time-lapse, los archivos de la biblioteca de pinceles, el menú de capas, las exportaciones y sus nombres de archivo, y los atajos de teclado; además de los bindings UniFFI de la aplicación Android |
| `android` | la aplicación Android (Gradle) |
| `desktop` | la aplicación de escritorio (egui), en desarrollo |
| `ios` | la aplicación para iPad (SwiftUI sobre `crates/core`) del proyecto original |
| `packaging` | el instalador de Windows y los paquetes de Linux del proyecto original |

*Las compilaciones solo se han probado en Windows 11.*

<br>

## Licencia

[MIT](LICENSE-MIT) o [Apache-2.0](LICENSE-APACHE), a tu elección.

- **Material de terceros:** la fuente Inter, los iconos de Lucide, los iconos de deshacer y rehacer de Material Symbols, los panoramas de luz incluidos en la aplicación y las bibliotecas con las que está hecha figuran en [NOTICE](NOTICE).
- **Todos los recursos**, con su autor, fuente y licencia, figuran en [ATTRIBUTION.md](ATTRIBUTION.md).
- **Los iconos** están dibujados con contornos vectoriales ([`tools/icons/draw_icons.py`](tools/icons/draw_icons.py), según la [guía de estilo](docs/icons/STYLE_GUIDE.md)).
- **La pintura de demostración**, *«Crepúsculo»* (Dusk), es obra propia de los autores originales, hecha en la aplicación.

<br>

## Notas personales

Intenta escribir los mensajes de commit en formato [semantic commit](https://kapeli.com/cheat_sheets/Semantic_Commits.docset/Contents/Resources/Documents/index). Usa `feat:` / `fix:` / `chore:` / `docs:` / etc.
