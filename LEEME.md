# Eco Icons - pack instalable

## Compilar el APK sin Android Studio (desde el celu o la PC)
1. Creá un repo en GitHub y subí TODO el contenido de esta carpeta (incluida la carpeta oculta `.github`).
2. Pestaña **Actions** > **Build APK** > **Run workflow**.
3. Cuando termine, bajá el artefacto `EcoIcons-apk`, descomprimilo e instalá el `.apk`.

## Compilar con Android Studio
Abrí la carpeta como proyecto > Build > Build APK(s).

## Usarlo
Smart Launcher > Ajustes > Aspecto > Paquete de iconos > Eco Icons.

## Si algún icono no se aplica
El `appfilter.xml` necesita el nombre exacto de la actividad de cada app. Los que no
tenía los adiviné. Para sacar los reales, ejecutá (con adb o con `rish` de Shizuku):

    cmd package query-activities --brief -a android.intent.action.MAIN -c android.intent.category.LAUNCHER > components.txt

Copiá `components.txt` a esta carpeta y corré `python3 tools/build_appfilter.py`
(o pegámelo en el chat y lo regenero yo).
