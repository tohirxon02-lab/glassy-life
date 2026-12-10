plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

val ksFile = System.getenv("GL_KEYSTORE_FILE")
val hasSigning = !ksFile.isNullOrBlank() && file(ksFile).exists()

android {
    namespace = "uz.shoolimxonov.glassylife"
    compileSdk = 36
    defaultConfig {
        applicationId = "uz.shoolimxonov.glassylife"
        minSdk = 24
        targetSdk = 36
        versionCode = 3
        versionName = "1.2.0"
    }
    signingConfigs {
        if (hasSigning) {
            create("upload") {
                storeFile = file(ksFile!!)
                storePassword = System.getenv("GL_KEYSTORE_PASSWORD")
                keyAlias = System.getenv("GL_KEY_ALIAS")
                keyPassword = System.getenv("GL_KEY_PASSWORD")
            }
        }
    }
    buildTypes {
        getByName("debug") { isMinifyEnabled = false }
        getByName("release") {
            isMinifyEnabled = false
            if (hasSigning) signingConfig = signingConfigs.getByName("upload")
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
}
