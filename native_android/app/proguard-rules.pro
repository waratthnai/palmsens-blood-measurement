# Add project specific ProGuard rules here.
# You can control the set of applied configuration files using the
# proguardFiles setting in build.gradle.

# Keep USB Serial classes
-keep class com.hoho.android.usbserial.** { *; }

# Keep Chart classes
-keep class com.github.mikephil.charting.** { *; }

# Kotlin
-dontwarn kotlin.**
-keepclassmembers class **$WhenMappings {
    <fields>;
}
