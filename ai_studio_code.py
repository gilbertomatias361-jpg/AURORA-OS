#!/usr/bin/env python3
"""
AURA OS — Autonomous Android AI Agent Project Generator
Generates all Gradle files, XML resources, AndroidManifest, and Kotlin/Jetpack Compose sources.
Usage: python3 setup_aura.py [target_directory]
"""

import os
import sys
from pathlib import Path

ROOT_DIR_NAME = sys.argv[1] if len(sys.argv) > 1 else "AuraOS"

FILES: dict[str, str] = {}

FILES["settings.gradle.kts"] = r'''pluginManagement {
    repositories {
        google {
            content {
                includeGroupByRegex("com\\.android.*")
                includeGroupByRegex("com\\.google.*")
                includeGroupByRegex("androidx.*")
            }
        }
        mavenCentral()
        gradlePluginPortal()
    }
}

dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}

rootProject.name = "AuraOS"
include(":app")
'''

FILES["build.gradle.kts"] = r'''plugins {
    id("com.android.application") version "8.7.3" apply false
    id("org.jetbrains.kotlin.android") version "2.0.21" apply false
    id("org.jetbrains.kotlin.plugin.compose") version "2.0.21" apply false
}
'''

FILES["gradle.properties"] = r'''org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
android.nonTransitiveRClass=true
'''

FILES["gradle/wrapper/gradle-wrapper.properties"] = r'''distributionBase=GRADLE_USER_HOME
distributionPath=wrapper/dists
distributionUrl=https\://services.gradle.org/distributions/gradle-8.9-bin.zip
networkTimeout=10000
validateDistributionUrl=true
zipStoreBase=GRADLE_USER_HOME
zipStorePath=wrapper/dists
'''

FILES["app/build.gradle.kts"] = r'''plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
}

android {
    namespace = "com.aura.os"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.aura.os"
        minSdk = 30
        targetSdk = 35
        versionCode = 1
        versionName = "1.0.0"

        vectorDrawables {
            useSupportLibrary = true
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions {
        jvmTarget = "17"
    }

    buildFeatures {
        compose = true
    }

    packaging {
        resources {
            excludes += "/META-INF/{AL2.0,LGPL2.1}"
        }
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.15.0")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.7")
    implementation("androidx.activity:activity-compose:1.9.3")

    val composeBom = platform("androidx.compose:compose-bom:2024.12.01")
    implementation(composeBom)
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-graphics")
    implementation("androidx.compose.ui:ui-tooling-preview")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.material:material-icons-extended")

    implementation("com.squareup.okhttp3:okhttp:4.12.0")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.9.0")

    debugImplementation("androidx.compose.ui:ui-tooling")
}
'''

FILES["app/proguard-rules.pro"] = r'''-keepattributes Signature
-keepattributes *Annotation*
-keep class com.aura.os.** { *; }
'''

FILES["app/src/main/AndroidManifest.xml"] = r'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_MICROPHONE" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <uses-permission
        android:name="android.permission.QUERY_ALL_PACKAGES"
        tools:ignore="QueryAllPackagesPermission" />

    <queries>
        <intent>
            <action android:name="android.speech.RecognitionService" />
        </intent>
        <intent>
            <action android:name="android.intent.action.TTS_SERVICE" />
        </intent>
        <intent>
            <action android:name="android.intent.action.MAIN" />
            <category android:name="android.intent.category.LAUNCHER" />
        </intent>
    </queries>

    <application
        android:allowBackup="false"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/Theme.AuraOS">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTop"
            android:theme="@style/Theme.AuraOS"
            android:windowSoftInputMode="adjustResize">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <service
            android:name=".overlay.FloatingOverlayService"
            android:enabled="true"
            android:exported="false"
            android:foregroundServiceType="microphone" />

        <service
            android:name=".accessibility.AuraAccessibilityService"
            android:enabled="true"
            android:exported="true"
            android:label="@string/accessibility_service_label"
            android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">
            <intent-filter>
                <action android:name="android.accessibilityservice.AccessibilityService" />
            </intent-filter>
            <meta-data
                android:name="android.accessibilityservice"
                android:resource="@xml/accessibility_config" />
        </service>

    </application>
</manifest>
'''

FILES["app/src/main/res/xml/accessibility_config.xml"] = r'''<?xml version="1.0" encoding="utf-8"?>
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:accessibilityEventTypes="typeWindowStateChanged|typeWindowContentChanged|typeViewClicked|typeViewFocused"
    android:accessibilityFeedbackType="feedbackGeneric"
    android:accessibilityFlags="flagDefault|flagIncludeNotImportantViews|flagReportViewIds|flagRetrieveInteractiveWindows"
    android:canPerformGestures="true"
    android:canRetrieveWindowContent="true"
    android:canTakeScreenshot="true"
    android:description="@string/accessibility_service_description"
    android:notificationTimeout="100"
    android:settingsActivity="com.aura.os.MainActivity" />
'''

FILES["app/src/main/res/values/strings.xml"] = r'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">AURA OS</string>
    <string name="accessibility_service_label">AURA OS Autonomous Engine</string>
    <string name="accessibility_service_description">Enables AURA OS to inspect screen elements, take fallback vision snapshots, and execute autonomous taps, swipes, and text input on your behalf.</string>
</resources>
'''

FILES["app/src/main/res/values/themes.xml"] = r'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.AuraOS" parent="android:Theme.Material.NoActionBar">
        <item name="android:windowBackground">#09090B</item>
        <item name="android:statusBarColor">#09090B</item>
        <item name="android:navigationBarColor">#09090B</item>
        <item name="android:windowLightStatusBar">false</item>
    </style>
</resources>
'''

FILES["app/src/main/res/drawable/ic_launcher_background.xml"] = r'''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#09090B"
        android:pathData="M0,0h108v108h-108z" />
    <path
        android:fillColor="#18181B"
        android:pathData="M54,12 A42,42 0 1,1 53.99,12 Z" />
</vector>
'''

FILES["app/src/main/res/drawable/ic_launcher_foreground.xml"] = r'''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#6366F1"
        android:pathData="M54,28 C68.36,28 80,39.64 80,54 C80,68.36 68.36,80 54,80 C39.64,80 28,68.36 28,54 C28,39.64 39.64,28 54,28 Z" />
    <path
        android:fillColor="#22D3EE"
        android:pathData="M54,39 C62.28,39 69,45.72 69,54 C69,62.28 62.28,69 54,69 C45.72,69 39,62.28 39,54 C39,45.72 45.72,39 54,39 Z" />
    <path
        android:fillColor="#09090B"
        android:pathData="M54,47 C57.87,47 61,50.13 61,54 C61,57.87 57.87,61 54,61 C50.13,61 47,57.87 47,54 C47,50.13 50.13,47 54,47 Z" />
</vector>
'''

FILES["app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml"] = r'''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
</adaptive-icon>
'''

FILES["app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml"] = r'''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
</adaptive-icon>
'''

FILES["app/src/main/java/com/aura/os/model/AuraModels.kt"] = r'''package com.aura.os.model

enum class AgentPhase(val label: String) {
    IDLE("STANDBY"),
    LISTENING("LISTENING"),
    THINKING("REASONING"),
    ACTING("EXECUTING"),
    AWAITING_CONFIRMATION("GUARDRAIL"),
    SPEAKING("SPEAKING"),
    ERROR("FAULT")
}

data class AuraLogEntry(
    val id: Long,
    val timestamp: String,
    val tag: String,
    val message: String,
    val isWarning: Boolean = false,
    val isError: Boolean = false
)

data class UiElementNode(
    val index: Int,
    val className: String,
    val text: String,
    val contentDesc: String,
    val viewId: String,
    val centerX: Int,
    val centerY: Int,
    val bounds: String,
    val clickable: Boolean,
    val editable: Boolean,
    val scrollable: Boolean
)

data class ScreenSnapshot(
    val packageName: String,
    val screenWidth: Int,
    val screenHeight: Int,
    val elements: List<UiElementNode>,
    val screenshotBase64: String? = null
)

data class AgentDecision(
    val thought: String,
    val action: String,
    val x: Int? = null,
    val y: Int? = null,
    val x2: Int? = null,
    val y2: Int? = null,
    val text: String? = null,
    val targetLabel: String? = null,
    val requiresConfirmation: Boolean = false
)

data class SupportedLanguage(
    val tag: String,
    val displayName: String,
    val shortCode: String
)
'''

FILES["app/src/main/java/com/aura/os/data/AuraStateBus.kt"] = r'''package com.aura.os.data

import com.aura.os.model.AgentPhase
import com.aura.os.model.AuraLogEntry
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.concurrent.atomic.AtomicLong

object AuraStateBus {
    private val _phase = MutableStateFlow(AgentPhase.IDLE)
    val phase: StateFlow<AgentPhase> = _phase.asStateFlow()

    private val _statusMessage = MutableStateFlow("Tap Orb to command")
    val statusMessage: StateFlow<String> = _statusMessage.asStateFlow()

    private val _transcript = MutableStateFlow("")
    val transcript: StateFlow<String> = _transcript.asStateFlow()

    private val _overlayActive = MutableStateFlow(false)
    val overlayActive: StateFlow<Boolean> = _overlayActive.asStateFlow()

    private val _accessibilityConnected = MutableStateFlow(false)
    val accessibilityConnected: StateFlow<Boolean> = _accessibilityConnected.asStateFlow()

    private val _logs = MutableStateFlow<List<AuraLogEntry>>(emptyList())
    val logs: StateFlow<List<AuraLogEntry>> = _logs.asStateFlow()

    private val idGen = AtomicLong(0L)
    private val timeFmt = SimpleDateFormat("HH:mm:ss", Locale.US)

    fun setPhase(phase: AgentPhase, status: String) {
        _phase.value = phase
        _statusMessage.value = status
    }

    fun setTranscript(text: String) {
        _transcript.value = text
    }

    fun setOverlayActive(active: Boolean) {
        _overlayActive.value = active
    }

    fun setAccessibilityConnected(connected: Boolean) {
        _accessibilityConnected.value = connected
    }

    fun log(
        tag: String,
        message: String,
        isWarning: Boolean = false,
        isError: Boolean = false
    ) {
        val entry = AuraLogEntry(
            id = idGen.incrementAndGet(),
            timestamp = synchronized(timeFmt) { timeFmt.format(Date()) },
            tag = tag,
            message = message,
            isWarning = isWarning,
            isError = isError
        )
        _logs.update { current -> (listOf(entry) + current).take(60) }
    }

    fun clearLogs() {
        _logs.value = emptyList()
    }
}
'''

FILES["app/src/main/java/com/aura/os/data/AuraPreferences.kt"] = r'''package com.aura.os.data

import android.content.Context
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import android.util.Base64
import com.aura.os.model.SupportedLanguage
import java.nio.charset.StandardCharsets
import java.security.KeyStore
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.SecretKey
import javax.crypto.spec.GCMParameterSpec

class AuraPreferences(context: Context) {

    private val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)

    fun saveApiKey(rawKey: String) {
        val trimmed = rawKey.trim()
        if (trimmed.isEmpty()) {
            prefs.edit().remove(KEY_API_ENCRYPTED).remove(KEY_API_IV).apply()
            return
        }
        val cipher = Cipher.getInstance(TRANSFORMATION)
        cipher.init(Cipher.ENCRYPT_MODE, getOrCreateSecretKey())
        val encrypted = cipher.doFinal(trimmed.toByteArray(StandardCharsets.UTF_8))
        val iv = cipher.iv
        prefs.edit()
            .putString(KEY_API_ENCRYPTED, Base64.encodeToString(encrypted, Base64.NO_WRAP))
            .putString(KEY_API_IV, Base64.encodeToString(iv, Base64.NO_WRAP))
            .apply()
    }

    fun getApiKey(): String {
        val encB64 = prefs.getString(KEY_API_ENCRYPTED, null) ?: return ""
        val ivB64 = prefs.getString(KEY_API_IV, null) ?: return ""
        return try {
            val encrypted = Base64.decode(encB64, Base64.NO_WRAP)
            val iv = Base64.decode(ivB64, Base64.NO_WRAP)
            val cipher = Cipher.getInstance(TRANSFORMATION)
            cipher.init(Cipher.DECRYPT_MODE, getOrCreateSecretKey(), GCMParameterSpec(128, iv))
            String(cipher.doFinal(encrypted), StandardCharsets.UTF_8)
        } catch (_: Exception) {
            ""
        }
    }

    fun saveModel(model: String) {
        prefs.edit().putString(KEY_MODEL, model.trim().ifEmpty { DEFAULT_MODEL }).apply()
    }

    fun getModel(): String = prefs.getString(KEY_MODEL, DEFAULT_MODEL) ?: DEFAULT_MODEL

    fun saveLanguageTag(tag: String) {
        prefs.edit().putString(KEY_LANGUAGE, tag).apply()
    }

    fun getLanguageTag(): String = prefs.getString(KEY_LANGUAGE, "en-US") ?: "en-US"

    fun setTtsEnabled(enabled: Boolean) {
        prefs.edit().putBoolean(KEY_TTS_ENABLED, enabled).apply()
    }

    fun isTtsEnabled(): Boolean = prefs.getBoolean(KEY_TTS_ENABLED, true)

    private fun getOrCreateSecretKey(): SecretKey {
        val keyStore = KeyStore.getInstance(ANDROID_KEYSTORE).apply { load(null) }
        val existing = keyStore.getKey(KEYSTORE_ALIAS, null) as? SecretKey
        if (existing != null) return existing

        val keyGenerator = KeyGenerator.getInstance(
            KeyProperties.KEY_ALGORITHM_AES,
            ANDROID_KEYSTORE
        )
        val spec = KeyGenParameterSpec.Builder(
            KEYSTORE_ALIAS,
            KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT
        )
            .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
            .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
            .setKeySize(256)
            .build()
        keyGenerator.init(spec)
        return keyGenerator.generateKey()
    }

    companion object {
        private const val PREFS_NAME = "aura_os_secure_prefs"
        private const val ANDROID_KEYSTORE = "AndroidKeyStore"
        private const val KEYSTORE_ALIAS = "aura_os_gemini_aes_key"
        private const val TRANSFORMATION = "AES/GCM/NoPadding"

        private const val KEY_API_ENCRYPTED = "api_key_enc"
        private const val KEY_API_IV = "api_key_iv"
        private const val KEY_MODEL = "gemini_model"
        private const val KEY_LANGUAGE = "voice_language_tag"
        private const val KEY_TTS_ENABLED = "tts_enabled"

        const val DEFAULT_MODEL = "gemini-2.5-flash"

        val SUPPORTED_LANGUAGES = listOf(
            SupportedLanguage("en-US", "English (US)", "EN"),
            SupportedLanguage("pt-PT", "Português", "PT"),
            SupportedLanguage("es-ES", "Español", "ES"),
            SupportedLanguage("fr-FR", "Français", "FR"),
            SupportedLanguage("de-DE", "Deutsch", "DE"),
            SupportedLanguage("it-IT", "Italiano", "IT"),
            SupportedLanguage("ja-JP", "日本語", "JA"),
            SupportedLanguage("zh-CN", "中文", "ZH"),
            SupportedLanguage("ar-SA", "العربية", "AR")
        )
    }
}
'''

FILES["app/src/main/java/com/aura/os/voice/AuraVoiceManager.kt"] = r'''package com.aura.os.voice

import android.content.Context
import android.content.Intent
import android.os.Bundle
import android.speech.RecognitionListener
import android.speech.RecognizerIntent
import android.speech.SpeechRecognizer
import android.speech.tts.TextToSpeech
import android.speech.tts.UtteranceProgressListener
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.suspendCancellableCoroutine
import kotlinx.coroutines.withContext
import kotlinx.coroutines.withTimeoutOrNull
import java.util.Locale
import java.util.UUID
import java.util.concurrent.ConcurrentHashMap
import kotlin.coroutines.resume

class AuraVoiceManager(private val context: Context) {

    @Volatile
    private var tts: TextToSpeech? = null

    @Volatile
    private var ttsReady = false

    private val ttsInitDeferred = CompletableDeferred<Boolean>()
    private val pendingUtterances = ConcurrentHashMap<String, CompletableDeferred<Unit>>()

    @Volatile
    private var activeRecognizer: SpeechRecognizer? = null

    init {
        initTts()
    }

    private fun initTts() {
        tts = TextToSpeech(context.applicationContext) { status ->
            ttsReady = status == TextToSpeech.SUCCESS
            if (ttsReady) {
                tts?.setOnUtteranceProgressListener(object : UtteranceProgressListener() {
                    override fun onStart(utteranceId: String?) {}
                    override fun onDone(utteranceId: String?) {
                        utteranceId?.let { pendingUtterances.remove(it)?.complete(Unit) }
                    }

                    @Deprecated("Deprecated in Java")
                    override fun onError(utteranceId: String?) {
                        utteranceId?.let { pendingUtterances.remove(it)?.complete(Unit) }
                    }

                    override fun onError(utteranceId: String?, errorCode: Int) {
                        utteranceId?.let { pendingUtterances.remove(it)?.complete(Unit) }
                    }
                })
            }
            if (!ttsInitDeferred.isCompleted) {
                ttsInitDeferred.complete(ttsReady)
            }
        }
    }

    suspend fun speakAndWait(text: String, languageTag: String) {
        if (text.isBlank()) return
        val initialized = withTimeoutOrNull(3_000L) { ttsInitDeferred.await() } ?: ttsReady
        if (!initialized) return

        val utteranceId = UUID.randomUUID().toString()
        val doneSignal = CompletableDeferred<Unit>()
        pendingUtterances[utteranceId] = doneSignal

        withContext(Dispatchers.Main) {
            val engine = tts ?: return@withContext
            val locale = Locale.forLanguageTag(languageTag)
            val result = engine.setLanguage(locale)
            if (result == TextToSpeech.LANG_MISSING_DATA || result == TextToSpeech.LANG_NOT_SUPPORTED) {
                engine.language = Locale.US
            }
            engine.setSpeechRate(1.05f)
            engine.speak(text, TextToSpeech.QUEUE_FLUSH, null, utteranceId)
        }

        withTimeoutOrNull(18_000L) {
            doneSignal.await()
        }
        pendingUtterances.remove(utteranceId)
    }

    fun stopSpeaking() {
        try {
            tts?.stop()
        } catch (_: Exception) {
        }
        pendingUtterances.values.forEach { it.complete(Unit) }
        pendingUtterances.clear()
    }

    suspend fun listenOnce(
        languageTag: String,
        onPartial: (String) -> Unit = {}
    ): Result<String> = withContext(Dispatchers.Main) {
        if (!SpeechRecognizer.isRecognitionAvailable(context)) {
            return