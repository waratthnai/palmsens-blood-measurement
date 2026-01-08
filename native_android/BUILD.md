# Build Instructions

## Quick Build (Windows)

```powershell
cd native_android
.\gradlew assembleDebug
```

APK location: `app\build\outputs\apk\debug\app-debug.apk`

## Open in Android Studio

1. Open Android Studio
2. File → Open → Select `native_android` folder
3. Wait for Gradle sync
4. Click "Run" (green play button) or Build → Build Bundle(s)/APK(s) → Build APK(s)

## Install APK

### Via ADB (USB Debugging enabled)
```powershell
adb install app\build\outputs\apk\debug\app-debug.apk
```

### Manual Install
1. Copy `app-debug.apk` to phone
2. Open file on phone
3. Tap "Install"
4. Allow installation from unknown sources if needed

## First Run

1. Connect PalmSens device via USB OTG
2. Open app
3. Grant USB permission
4. Tap "Scan Devices"
5. Select your device
6. Start measuring!

## Requirements

- Android 7.0+ (API 24)
- USB OTG support
- PalmSens device
- ~10 MB storage
