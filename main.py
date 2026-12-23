import os

def w(p, t):
    d = os.path.dirname(p)
    if d: os.makedirs(d, exist_ok=True)
    open(p, 'w', encoding='utf-8').write(t.strip() + '\n')

NS = 'xmlns:android="http://schemas.android.com/apk/res/android"'
LP = 'android:layout_width="match_parent" android:layout_height="wrap_content"'

# ---------- GRADLE ----------
w('README.md', '# ProfitRide 6.0')
w('local.properties', 'sdk.dir=' + os.environ.get('ANDROID_HOME', '/opt/android-sdk'))
w('gradle.properties', 'android.useAndroidX=true\norg.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8')
w('settings.gradle', '''
pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories { google(); mavenCentral() }
}
rootProject.name = "ProfitRide"
include ':app'
''')
w('build.gradle', '''
plugins {
    id 'com.android.application' version '9.0.0' apply false
}
''')
w('app/build.gradle', '''
plugins { id 'com.android.application' }
android {
    namespace 'ro.profitride'
    compileSdk 36
    defaultConfig { applicationId "ro.profitride"; minSdk 24; targetSdk 36; versionCode 61; versionName "6.1" }
    compileOptions { sourceCompatibility JavaVersion.VERSION_17; targetCompatibility JavaVersion.VERSION_17 }
}
kotlin {
    jvmToolchain(17)
}
dependencies {
    implementation 'androidx.appcompat:appcompat:1.6.1'
    implementation 'androidx.core:core-ktx:1.12.0'
    implementation 'androidx.work:work-runtime-ktx:2.9.0'
}
''')

# ---------- MANIFEST ----------
w('app/src/main/AndroidManifest.xml', '''
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>
    <uses-permission android:name="android.permission.VIBRATE"/>
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <queries><intent><action android:name="android.intent.action.TTS_SERVICE"/></intent></queries>
    <application android:name=".App" android:allowBackup="true" android:icon="@drawable/ic_car" android:label="ProfitRide"
        android:theme="@style/Theme.AppCompat.DayNight.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
        </activity>
        <activity android:name=".SettingsActivity"/>
        <activity android:name=".SummaryActivity"/>
        <activity android:name=".TripsActivity"/>
        <activity android:name=".TripDetailActivity"/>
        <activity android:name=".HoursActivity"/>
        <activity android:name=".CashActivity"/>
        <activity android:name=".FuelActivity"/>
        <activity android:name=".VehicleActivity"/>
        <service android:name=".OfferReader" android:exported="true" android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">
            <intent-filter><action android:name="android.accessibilityservice.AccessibilityService"/></intent-filter>
            <meta-data android:name="android.accessibilityservice" android:resource="@xml/accessibility_service_config"/>
        </service>
    </application>
</manifest>
''')

w('app/src/main/res/drawable/ic_car.xml', '''
<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#000000" android:pathData="M0,0h108v108h-108z"/>
    <path android:strokeColor="#00E676" android:strokeWidth="11" android:strokeLineCap="round" android:strokeLineJoin="round" android:fillColor="#00000000" android:pathData="M48,24 L48,84 M48,24 L68,24 Q84,24 84,39 Q84,54 68,54 L48,54 M65,54 L84,84"/>
    <path android:strokeColor="#00E676" android:strokeWidth="11" android:strokeLineCap="round" android:strokeLineJoin="round" android:fillColor="#00000000" android:pathData="M22,24 L22,84 M22,24 L44,24 Q60,24 60,39 Q60,54 44,54 L22,54"/>
</vector>
''')

# Config cu notificationTimeout=600 si flags restrânse (performanță + baterie)
w('app/src/main/res/xml/accessibility_service_config.xml', '''
<?xml version="1.0" encoding="utf-8"?>
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:accessibilityEventTypes="typeViewClicked|typeViewScrolled|typeWindowStateChanged|typeWindowContentChanged"
    android:accessibilityFeedbackType="feedbackGeneric"
    android:accessibilityFlags="flagDefault|flagRetrieveInteractiveWindows"
    android:canRetrieveWindowContent="true"
    android:notificationTimeout="600"
    android:description="@string/acc_desc"/>
''')

w('app/src/main/res/values/strings.xml', '''
<resources>
    <string name="app_name">ProfitRide</string>
    <string name="acc_desc">Citește ofertele Bolt și Uber</string>
</resources>
''')

# Contrast mărit pentru text_secondary: #8FA399 -> #7A8A7F
COLORS = '''
<resources>
    <color name="bg_start">#000000</color>
    <color name="bg_end">#031007</color>
    <color name="card">#CC0E1410</color>
    <color name="card_solid">#CC0E1410</color>
    <color name="card_stroke">#3D00E676</color>
    <color name="card_header">#2200E676</color>
    <color name="text_primary">#F2F5F3</color>
    <color name="text_secondary">#7A8A7F</color>
    <color name="text_dim">#667066</color>
    <color name="accent_green">#00E676</color>
    <color name="accent_green_bright">#39FF9C</color>
    <color name="accent_green_dim">#1DB876</color>
    <color name="accent_blue">#00B0FF</color>
    <color name="accent_amber">#FFC107</color>
    <color name="accent_red">#FF5252</color>
    <color name="accent_red_dim">#E57373</color>
    <color name="chip_bg">#22FFFFFF</color>
    <color name="chip_priority">#33FFFFFF</color>
    <color name="grid_line">#1F00E676</color>
    <color name="badge_bolt">#1B5E3F</color>
    <color name="badge_uber">#1A1A1A</color>
</resources>
'''
w('app/src/main/res/values/colors.xml', COLORS)
w('app/src/main/res/values-night/colors.xml', COLORS)

# ---------- DRAWABLES ----------
w('app/src/main/res/drawable/bg_grid.xml', '''
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="360dp" android:height="640dp"
    android:viewportWidth="360" android:viewportHeight="640">
    <path android:strokeColor="#2200E676" android:strokeWidth="1" android:fillColor="#00000000"
        android:pathData="M0,120 L360,120 M0,240 L360,240 M0,360 L360,360 M0,480 L360,480 M0,600 L360,600"/>
    <path android:strokeColor="#2200E676" android:strokeWidth="1" android:fillColor="#00000000"
        android:pathData="M0,640 L110,-100 M60,640 L130,-100 M120,640 L150,-100 M180,640 L180,-100 M240,640 L210,-100 M300,640 L230,-100 M360,640 L250,-100"/>
</vector>
''')

w('app/src/main/res/drawable/bg_gradient.xml', '''
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape><gradient android:startColor="@color/bg_start" android:endColor="@color/bg_end" android:angle="270"/></shape>
    </item>
    <item android:drawable="@drawable/bg_grid" android:gravity="fill"/>
</layer-list>
''')

w('app/src/main/res/drawable/card_bg.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/card"/>
    <stroke android:width="1dp" android:color="@color/card_stroke"/>
    <corners android:radius="20dp"/>
</shape>
''')

w('app/src/main/res/drawable/card_header_bg.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/card_header"/>
    <corners android:topLeftRadius="20dp" android:topRightRadius="20dp"/>
</shape>
''')

w('app/src/main/res/drawable/rounded_btn.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#FFFFFF"/><corners android:radius="28dp"/>
</shape>
''')

w('app/src/main/res/drawable/rounded_green.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#4CAF50"/><corners android:radius="28dp"/>
</shape>
''')

w('app/src/main/res/drawable/rounded_orange.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#FF9800"/><corners android:radius="28dp"/>
</shape>
''')

w('app/src/main/res/drawable/rounded_purple.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#9C27B0"/><corners android:radius="28dp"/>
</shape>
''')

w('app/src/main/res/drawable/rounded_red.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#F44336"/><corners android:radius="28dp"/>
</shape>
''')

w('app/src/main/res/drawable/pill_outline.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#0A00E676"/>
    <stroke android:width="1.5dp" android:color="@color/accent_green"/>
    <corners android:radius="30dp"/>
</shape>
''')

w('app/src/main/res/drawable/pill_dark.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#33FFFFFF"/>
    <corners android:radius="30dp"/>
</shape>
''')

w('app/src/main/res/drawable/pill_green_fill.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/accent_green"/>
    <corners android:radius="30dp"/>
</shape>
''')

w('app/src/main/res/drawable/pill_yellow_fill.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/accent_amber"/>
    <corners android:radius="30dp"/>
</shape>
''')

w('app/src/main/res/drawable/chip_bg.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/chip_bg"/>
    <corners android:radius="12dp"/>
</shape>
''')

w('app/src/main/res/drawable/chip_green.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#2200E676"/>
    <corners android:radius="12dp"/>
</shape>
''')

w('app/src/main/res/drawable/badge_bolt.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/badge_bolt"/>
    <corners android:radius="20dp"/>
</shape>
''')

w('app/src/main/res/drawable/badge_uber.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/badge_uber"/>
    <corners android:radius="20dp"/>
</shape>
''')

w('app/src/main/res/drawable/dot_green.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <solid android:color="@color/accent_green"/>
</shape>
''')

w('app/src/main/res/drawable/dot_gray.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <solid android:color="#5A6A63"/>
</shape>
''')

# ---------- LAYOUTS ----------
w('app/src/main/res/layout/activity_main.xml',
  '<?xml version="1.0" encoding="utf-8"?>\n'
  '<ScrollView ' + NS + ' android:layout_width="match_parent" android:layout_height="match_parent" '
  'android:fillViewport="true" android:background="@drawable/bg_gradient">'
  '<LinearLayout android:orientation="vertical" android:paddingBottom="24dp" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" android:paddingLeft="16dp" android:paddingRight="16dp" android:paddingTop="14dp" ' + LP + '>'
  '<TextView android:id="@+id/btnMenu" android:text="▦" android:textSize="22sp" android:textColor="@color/accent_green" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginRight="12dp"/>'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" android:background="@drawable/pill_outline" android:paddingLeft="14dp" android:paddingRight="14dp" android:paddingTop="6dp" android:paddingBottom="6dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<View android:background="@drawable/dot_green" android:layout_width="8dp" android:layout_height="8dp"/>'
  '<TextView android:id="@+id/tvSessionPill" android:text="La drum din 00:00" android:textColor="@color/text_primary" android:textSize="12sp" android:layout_marginLeft="8dp" android:singleLine="true" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:gravity="center" android:paddingTop="6dp" ' + LP + '>'
  '<ro.profitride.GoalGaugeView android:id="@+id/goalGauge" android:layout_width="260dp" android:layout_height="260dp"/>'
  '</LinearLayout>'
  '<TextView android:id="@+id/tvGaugeInfo" android:gravity="center" android:paddingLeft="32dp" android:paddingRight="32dp" android:layout_marginTop="4dp" android:textColor="@color/text_primary" android:textSize="14sp" android:lineSpacingExtra="2dp" ' + LP + '/>'
  '<LinearLayout android:orientation="horizontal" android:gravity="center" android:paddingLeft="12dp" android:paddingRight="12dp" android:layout_marginTop="14dp" ' + LP + '>'
  '<ro.profitride.MiniGaugeView android:id="@+id/miniTrips" android:layout_width="0dp" android:layout_weight="1" android:layout_height="110dp"/>'
  '<ro.profitride.MiniGaugeView android:id="@+id/miniPerHour" android:layout_width="0dp" android:layout_weight="1" android:layout_height="110dp"/>'
  '<ro.profitride.MiniGaugeView android:id="@+id/miniCash" android:layout_width="0dp" android:layout_weight="1" android:layout_height="110dp"/>'
  '<ro.profitride.MiniGaugeView android:id="@+id/miniKm" android:layout_width="0dp" android:layout_weight="1" android:layout_height="110dp"/>'
  '</LinearLayout>'
  '<LinearLayout android:id="@+id/lastTripCard" android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginLeft="16dp" android:layout_marginRight="16dp" android:layout_marginTop="14dp" android:visibility="gone" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:id="@+id/tvLastLabel" android:text="ULTIMA CURSĂ" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvLastPlatform" android:text="" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" android:layout_marginTop="4dp" ' + LP + '>'
  '<TextView android:id="@+id/tvLastPrice" android:text="0,00 lei" android:textColor="@color/accent_green" android:textSize="24sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvLastRemain" android:text="" android:textColor="@color/text_secondary" android:textSize="12sp" android:layout_marginLeft="10dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:text="›" android:textColor="@color/text_secondary" android:textSize="22sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<TextView android:id="@+id/tvLastDetails" android:text="" android:textColor="@color/text_secondary" android:textSize="12sp" android:layout_marginTop="4dp" ' + LP + '/>'
  '</LinearLayout>'
  '<LinearLayout android:id="@+id/btnVehicle" android:orientation="horizontal" android:gravity="center_vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginLeft="16dp" android:layout_marginRight="16dp" android:layout_marginTop="12dp" ' + LP + '>'
  '<TextView android:text="🚗" android:textSize="22sp" android:layout_marginRight="12dp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<LinearLayout android:orientation="vertical" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<TextView android:text="Vehicul" android:textColor="@color/text_primary" android:textSize="14sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvVehicleSub" android:text="Alerte expirare documente" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<TextView android:text="›" android:textColor="@color/text_secondary" android:textSize="22sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<Button android:id="@+id/btnStop" android:text="■  Oprește" android:background="@drawable/pill_outline" android:textColor="@color/text_primary" android:textSize="16sp" android:textStyle="bold" android:layout_marginLeft="16dp" android:layout_marginRight="16dp" android:layout_marginTop="12dp" ' + LP + '/>'
  '<LinearLayout android:orientation="horizontal" android:paddingLeft="12dp" android:paddingRight="12dp" android:layout_marginTop="14dp" android:layout_width="match_parent" android:layout_height="wrap_content">'
  '<Button android:id="@+id/btnCalc" android:text="Sumar" android:textSize="11sp" android:textColor="#FFFFFF" android:textStyle="bold" android:background="@drawable/rounded_green" android:layout_width="0dp" android:layout_weight="1" android:layout_height="48dp" android:layout_margin="4dp" android:padding="0dp" android:singleLine="true" android:elevation="4dp"/>'
  '<Button android:id="@+id/btnAccessibility" android:text="Acces." android:textSize="11sp" android:textColor="#FFFFFF" android:textStyle="bold" android:background="@drawable/rounded_orange" android:layout_width="0dp" android:layout_weight="1" android:layout_height="48dp" android:layout_margin="4dp" android:padding="0dp" android:singleLine="true" android:elevation="4dp"/>'
  '<Button android:id="@+id/btnOverlay" android:text="Overlay" android:textSize="11sp" android:textColor="#FFFFFF" android:textStyle="bold" android:background="@drawable/rounded_purple" android:layout_width="0dp" android:layout_weight="1" android:layout_height="48dp" android:layout_margin="4dp" android:padding="0dp" android:singleLine="true" android:elevation="4dp"/>'
  '<Button android:id="@+id/btnDebug" android:text="Log" android:textSize="11sp" android:textColor="#FFFFFF" android:textStyle="bold" android:background="@drawable/rounded_red" android:layout_width="0dp" android:layout_weight="1" android:layout_height="48dp" android:layout_margin="4dp" android:padding="0dp" android:singleLine="true" android:elevation="4dp"/>'
  '</LinearLayout>'
  '</LinearLayout></ScrollView>')

w('app/src/main/res/layout/activity_trips.xml',
  '<?xml version="1.0" encoding="utf-8"?>\n'
  '<LinearLayout ' + NS + ' android:orientation="vertical" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/bg_gradient">'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" android:paddingLeft="16dp" android:paddingRight="16dp" android:paddingTop="14dp" ' + LP + '>'
  '<TextView android:id="@+id/btnBack" android:text="←" android:textSize="22sp" android:textColor="@color/text_primary" android:layout_width="wrap_content" android:layout_height="wrap_content" android:paddingRight="14dp"/>'
  '<LinearLayout android:orientation="vertical" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<TextView android:id="@+id/tvTripsTitle" android:text="Cursele" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvTripsDate" android:text="" android:textColor="@color/text_secondary" android:textSize="12sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<TextView android:id="@+id/btnInfo" android:text="ⓘ" android:textColor="@color/accent_green" android:textSize="20sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<ListView android:id="@+id/lvTrips" android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:divider="@android:color/transparent" android:dividerHeight="8dp" android:paddingLeft="16dp" android:paddingRight="16dp" android:paddingTop="8dp" android:clipToPadding="false"/>'
  '</LinearLayout>')

w('app/src/main/res/layout/activity_trip_detail.xml',
  '<?xml version="1.0" encoding="utf-8"?>\n'
  '<ScrollView ' + NS + ' android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/bg_gradient">'
  '<LinearLayout android:orientation="vertical" android:padding="16dp" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" ' + LP + '>'
  '<TextView android:id="@+id/btnBack" android:text="←" android:textSize="22sp" android:textColor="@color/text_primary" android:layout_width="wrap_content" android:layout_height="wrap_content" android:paddingRight="14dp"/>'
  '<LinearLayout android:orientation="vertical" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<TextView android:id="@+id/tvDetailTitle" android:text="Cursa" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvDetailDate" android:text="" android:textColor="@color/text_secondary" android:textSize="12sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" ' + LP + '>'
  '<TextView android:id="@+id/tvDetailBadge" android:text="BOLT" android:textColor="#FFFFFF" android:textStyle="bold" android:textSize="11sp" android:paddingLeft="10dp" android:paddingRight="10dp" android:paddingTop="4dp" android:paddingBottom="4dp" android:background="@drawable/chip_green" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvDetailPlatform" android:text="Bolt · cash" android:textColor="@color/text_secondary" android:textSize="13sp" android:layout_marginLeft="8dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvDetailPrice" android:text="0,00" android:textColor="@color/text_primary" android:textSize="28sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" android:layout_marginTop="6dp" ' + LP + '>'
  '<TextView android:id="@+id/tvDetailRoute" android:text="" android:textColor="@color/text_primary" android:textSize="17sp" android:textStyle="bold" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvDetailConfirm" android:text="" android:textColor="@color/accent_green" android:textSize="12sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<TextView android:id="@+id/tvDetailKm" android:text="" android:textColor="@color/text_secondary" android:textSize="12sp" android:layout_marginTop="4dp" ' + LP + '/>'
  '<TextView android:id="@+id/tvDetailArea" android:text="" android:textColor="@color/text_dim" android:textSize="11sp" android:layout_marginTop="2dp" ' + LP + '/>'
  '<LinearLayout android:orientation="horizontal" android:layout_marginTop="10dp" ' + LP + '>'
  '<TextView android:id="@+id/tvDetailRonKm" android:text="" android:textColor="@color/text_primary" android:textSize="12sp" android:paddingLeft="12dp" android:paddingRight="12dp" android:paddingTop="6dp" android:paddingBottom="6dp" android:background="@drawable/pill_dark" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvDetailRonH" android:text="" android:textColor="@color/text_primary" android:textSize="12sp" android:paddingLeft="12dp" android:paddingRight="12dp" android:paddingTop="6dp" android:paddingBottom="6dp" android:background="@drawable/pill_dark" android:layout_marginLeft="8dp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:id="@+id/uncertainCard" android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" android:visibility="gone" ' + LP + '>'
  '<TextView android:text="N-am văzut finalul. S-a făcut cursa?" android:textColor="@color/accent_amber" android:textStyle="bold" android:textSize="15sp" ' + LP + '/>'
  '<LinearLayout android:orientation="horizontal" android:layout_marginTop="10dp" ' + LP + '>'
  '<Button android:id="@+id/btnYes" android:text="Da" android:background="@drawable/pill_green_fill" android:textColor="#000000" android:textStyle="bold" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<Button android:id="@+id/btnNo" android:text="Nu" android:background="@drawable/pill_dark" android:textColor="@color/text_primary" android:layout_marginLeft="8dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<TextView android:id="@+id/tvTimelineOffer" android:textColor="@color/text_primary" android:textSize="13sp" ' + LP + '/>'
  '<TextView android:id="@+id/tvTimelineArrival" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_marginTop="6dp" ' + LP + '/>'
  '<TextView android:id="@+id/tvTimelineFinal" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_marginTop="6dp" ' + LP + '/>'
  '</LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:id="@+id/tvDetailPaidLabel" android:text="Pasagerul plătește cash" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvDetailPaidValue" android:text="" android:textColor="@color/text_primary" android:textSize="14sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<View android:background="@color/card_stroke" android:layout_marginTop="8dp" android:layout_marginBottom="8dp" android:layout_width="match_parent" android:layout_height="1px"/>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:id="@+id/tvDetailComLabel" android:text="Comision Bolt și impozit reținut de Bolt" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvDetailCom" android:text="" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<View android:background="@color/card_stroke" android:layout_marginTop="8dp" android:layout_marginBottom="8dp" android:layout_width="match_parent" android:layout_height="1px"/>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:text="Rămâne după comision" android:textColor="@color/text_primary" android:textStyle="bold" android:textSize="14sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvDetailNet" android:text="" android:textColor="@color/accent_green" android:textSize="15sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<View android:background="@color/card_stroke" android:layout_marginTop="8dp" android:layout_marginBottom="8dp" android:layout_width="match_parent" android:layout_height="1px"/>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:text="Față de ofertă" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvDetailVsOffer" android:text="" android:textColor="@color/text_secondary" android:textSize="13sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<Button android:id="@+id/btnEditSum" android:text="✎  Modifică suma" android:background="@drawable/pill_outline" android:textColor="@color/accent_green" android:textStyle="bold" android:layout_marginTop="14dp" ' + LP + '/>'
  '<Button android:id="@+id/btnDeleteTrip" android:text="Șterge cursa" android:background="@drawable/pill_dark" android:textColor="@color/accent_red" android:layout_marginTop="8dp" ' + LP + '/>'
  '</LinearLayout></ScrollView>')

# Summary: adaug card impozit + card km
w('app/src/main/res/layout/activity_summary.xml',
  '<?xml version="1.0" encoding="utf-8"?>\n'
  '<LinearLayout ' + NS + ' android:orientation="vertical" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/bg_gradient">'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" android:paddingLeft="16dp" android:paddingRight="16dp" android:paddingTop="14dp" ' + LP + '>'
  '<TextView android:id="@+id/btnBack" android:text="←" android:textSize="22sp" android:textColor="@color/text_primary" android:layout_width="wrap_content" android:layout_height="wrap_content" android:paddingRight="14dp"/>'
  '<TextView android:id="@+id/tvSummaryTitle" android:text="Sumar" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" android:gravity="center" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/btnInfo" android:text="ⓘ" android:textColor="@color/accent_green" android:textSize="20sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" android:background="@drawable/pill_dark" android:padding="4dp" android:layout_marginLeft="16dp" android:layout_marginRight="16dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<TextView android:id="@+id/tabDay" android:text="Ziua" android:gravity="center" android:textColor="@color/text_secondary" android:textSize="14sp" android:paddingTop="8dp" android:paddingBottom="8dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tabWeek" android:text="Săptămâna" android:gravity="center" android:textColor="@color/text_secondary" android:textSize="14sp" android:paddingTop="8dp" android:paddingBottom="8dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tabMonth" android:text="Luna" android:gravity="center" android:textColor="@color/text_secondary" android:textSize="14sp" android:paddingTop="8dp" android:paddingBottom="8dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tabYear" android:text="Anul" android:gravity="center" android:textColor="@color/text_secondary" android:textSize="14sp" android:paddingTop="8dp" android:paddingBottom="8dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<ScrollView android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:paddingLeft="16dp" android:paddingRight="16dp" android:layout_marginTop="10dp">'
  '<LinearLayout android:orientation="vertical" ' + LP + '>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<LinearLayout android:orientation="vertical" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<TextView android:id="@+id/tvBigLabel" android:text="DECEMBRIE" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvBigAmount" android:text="0 lei" android:textColor="@color/accent_green" android:textSize="30sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:gravity="end" android:layout_width="wrap_content" android:layout_height="wrap_content">'
  '<TextView android:id="@+id/tvGoalLabel" android:text="ținta atinsă în" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvGoalDays" android:text="0 din 0 zile" android:textColor="@color/accent_green" android:textSize="14sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<ro.profitride.CalendarGridView android:id="@+id/calendarGrid" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="10dp" android:visibility="gone"/>'
  '<ro.profitride.BarChartView android:id="@+id/yearChart" android:layout_width="match_parent" android:layout_height="170dp" android:layout_marginTop="10dp" android:visibility="gone"/>'
  '</LinearLayout>'
  '<LinearLayout android:id="@+id/statsCard" android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:text="Bolt" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvSumBolt" android:text="-" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<TextView android:id="@+id/tvSumBoltSub" android:text="" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_marginTop="2dp" ' + LP + '/>'
  '<View android:background="@color/card_stroke" android:layout_marginTop="8dp" android:layout_marginBottom="8dp" android:layout_width="match_parent" android:layout_height="1px"/>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:text="Uber" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvSumUber" android:text="-" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<TextView android:id="@+id/tvSumUberSub" android:text="" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_marginTop="2dp" ' + LP + '/>'
  '<View android:background="@color/card_stroke" android:layout_marginTop="8dp" android:layout_marginBottom="8dp" android:layout_width="match_parent" android:layout_height="1px"/>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:text="La drum" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvSumTime" android:text="-" android:textColor="@color/accent_amber" android:textSize="14sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<View android:background="@color/card_stroke" android:layout_marginTop="8dp" android:layout_marginBottom="8dp" android:layout_width="match_parent" android:layout_height="1px"/>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:text="Km din oferte" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvSumKm" android:text="-" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<View android:background="@color/card_stroke" android:layout_marginTop="8dp" android:layout_marginBottom="8dp" android:layout_width="match_parent" android:layout_height="1px"/>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:text="Cea mai bună zi" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvSumBestDay" android:text="-" android:textColor="@color/accent_green" android:textSize="14sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:id="@+id/taxCard" android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" android:visibility="gone" ' + LP + '>'
  '<TextView android:text="IMPOZIT ESTIMAT (10% PFA)" android:textColor="@color/text_secondary" android:textSize="11sp" ' + LP + '/>'
  '<LinearLayout android:orientation="horizontal" android:layout_marginTop="6dp" ' + LP + '>'
  '<TextView android:text="Venit net" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvTaxGross" android:text="-" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<LinearLayout android:orientation="horizontal" android:layout_marginTop="4dp" ' + LP + '>'
  '<TextView android:text="Impozit (10%)" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvTaxAmount" android:text="-" android:textColor="@color/accent_red" android:textSize="13sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<View android:background="@color/card_stroke" android:layout_marginTop="8dp" android:layout_marginBottom="8dp" android:layout_width="match_parent" android:layout_height="1px"/>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:text="Net după impozit" android:textColor="@color/text_primary" android:textSize="14sp" android:textStyle="bold" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvTaxNet" android:text="-" android:textColor="@color/accent_green" android:textSize="16sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<TextView android:text="Estimare informativă. Consultă contabilul pentru cifre exacte." android:textColor="@color/text_dim" android:textSize="10sp" android:layout_marginTop="6dp" ' + LP + '/>'
  '</LinearLayout>'
  '<LinearLayout android:id="@+id/cashSplitCard" android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" android:visibility="gone" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:id="@+id/tvSumCash" android:text="-" android:textColor="@color/accent_green" android:textSize="14sp" android:textStyle="bold" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvSumCard" android:text="-" android:textColor="@color/text_primary" android:textSize="14sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:id="@+id/tripsCard" android:orientation="vertical" android:background="@drawable/card_bg" android:layout_marginTop="10dp" android:visibility="gone" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" android:background="@drawable/card_header_bg" android:padding="14dp" ' + LP + '>'
  '<TextView android:id="@+id/tvSumTrips" android:text="Cursele" android:textColor="@color/text_primary" android:textSize="15sp" android:textStyle="bold" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:text="LEI · LEI/KM" android:textColor="@color/text_secondary" android:textSize="10sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<TextView android:id="@+id/tvSumTripsBody" android:text="" android:textColor="@color/text_primary" android:textSize="13sp" android:fontFamily="monospace" android:padding="14dp" android:lineSpacingExtra="4dp" ' + LP + '/>'
  '<TextView android:id="@+id/tvSumTripsMore" android:text="Toate cursele ›" android:textColor="@color/text_secondary" android:textSize="13sp" android:padding="14dp" android:layout_width="match_parent" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<LinearLayout android:id="@+id/bestRejRow" android:orientation="horizontal" android:layout_marginTop="10dp" android:visibility="gone" ' + LP + '>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<TextView android:text="CEA MAI BUNĂ" android:textColor="@color/text_secondary" android:textSize="10sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvBestPrice" android:text="-" android:textColor="@color/text_primary" android:textSize="18sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvBestDetail" android:text="" android:textColor="@color/text_secondary" android:textSize="10sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginLeft="8dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<TextView android:text="REFUZATE" android:textColor="@color/text_secondary" android:textSize="10sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvRejAvg" android:text="-" android:textColor="@color/text_primary" android:textSize="18sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvRejCount" android:text="" android:textColor="@color/text_secondary" android:textSize="10sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:id="@+id/kmCard" android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" android:visibility="gone" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:text="KM DIN OFERTE" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvKmTotal" android:text="0 km" android:textColor="@color/text_primary" android:textSize="18sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<ProgressBar android:id="@+id/pbKm" style="?android:attr/progressBarStyleHorizontal" android:max="100" android:progress="0" android:layout_marginTop="6dp" android:layout_width="match_parent" android:layout_height="12dp"/>'
  '<TextView android:id="@+id/tvKmDetail" android:text="" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_marginTop="6dp" ' + LP + '/>'
  '<LinearLayout android:orientation="horizontal" android:layout_marginTop="6dp" ' + LP + '>'
  '<TextView android:id="@+id/tvKmFuel" android:text="" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvKmFuelTotal" android:text="" android:textColor="@color/text_primary" android:textSize="13sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<TextView android:text="⚠ Sumele sunt preluate automat și pot diferi de cele finale, din cauza bacșișului, a ajustărilor sau a curselor pe ambele platforme. Valorile oficiale sunt cele din Uber și Bolt. Verifică-le și corectează aici orice diferență." android:textColor="#7A8A7F" android:textSize="11sp" android:paddingTop="12dp" android:paddingBottom="16dp" android:lineSpacingExtra="2dp" ' + LP + '/>'
  '</LinearLayout></ScrollView></LinearLayout>')

w('app/src/main/res/layout/activity_hours.xml',
  '<?xml version="1.0" encoding="utf-8"?>\n'
  '<ScrollView ' + NS + ' android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/bg_gradient">'
  '<LinearLayout android:orientation="vertical" android:padding="16dp" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" ' + LP + '>'
  '<TextView android:id="@+id/btnBack" android:text="←" android:textSize="22sp" android:textColor="@color/text_primary" android:layout_width="wrap_content" android:layout_height="wrap_content" android:paddingRight="14dp"/>'
  '<LinearLayout android:orientation="vertical" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<TextView android:text="Orele de azi" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvHoursDate" android:text="" android:textColor="@color/text_secondary" android:textSize="12sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:id="@+id/tvRateBig" android:text="0" android:textColor="@color/accent_green" android:textSize="30sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:text=" lei/oră azi" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_gravity="center_vertical" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<TextView android:id="@+id/tvTotalLine" android:text="" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_marginTop="6dp" android:lineSpacingExtra="2dp" ' + LP + '/>'
  '<TextView android:id="@+id/tvTipLine" android:text="" android:textColor="@color/text_secondary" android:textSize="13sp" android:layout_marginTop="4dp" ' + LP + '/>'
  '<LinearLayout android:orientation="horizontal" android:layout_marginTop="8dp" ' + LP + '>'
  '<TextView android:id="@+id/tvTargetLine" android:text="" android:textColor="@color/text_primary" android:textSize="12sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvAvg7Line" android:text="" android:textColor="@color/text_primary" android:textSize="12sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<TextView android:id="@+id/tvWithClient" android:text="" android:textColor="@color/accent_amber" android:textSize="15sp" android:textStyle="bold" ' + LP + '/>'
  '<TextView android:id="@+id/tvWithoutClient" android:text="" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_marginTop="4dp" ' + LP + '/>'
  '<ProgressBar android:id="@+id/pbClient" style="?android:attr/progressBarStyleHorizontal" android:max="100" android:progress="0" android:layout_marginTop="8dp" android:layout_width="match_parent" android:layout_height="10dp"/>'
  '<TextView android:text="Fără client înseamnă timpul până la client și așteptarea între curse." android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_marginTop="8dp" ' + LP + '/>'
  '</LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<TextView android:text="LEI PE FIECARE ORĂ" android:textColor="@color/text_secondary" android:textSize="11sp" ' + LP + '/>'
  '<ro.profitride.BarChartView android:id="@+id/chartHours" android:layout_width="match_parent" android:layout_height="170dp" android:layout_marginTop="6dp"/>'
  '<TextView android:id="@+id/tvChartLegend" android:text="" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_marginTop="6dp" ' + LP + '/>'
  '</LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" android:layout_marginBottom="20dp" ' + LP + '>'
  '<TextView android:text="Orele tale cele mai bune" android:textColor="@color/text_primary" android:textSize="15sp" android:textStyle="bold" ' + LP + '/>'
  '<TextView android:text="din ultimele 30 de zile" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_marginTop="2dp" ' + LP + '/>'
  '<TextView android:id="@+id/tvBestHoursBody" android:text="După câteva zile de lucru îți arătăm aici orele în care câștigi cel mai bine." android:textColor="@color/text_secondary" android:textSize="12sp" android:layout_marginTop="8dp" ' + LP + '/>'
  '</LinearLayout></LinearLayout></ScrollView>')

w('app/src/main/res/layout/activity_cash.xml',
  '<?xml version="1.0" encoding="utf-8"?>\n'
  '<ScrollView ' + NS + ' android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/bg_gradient">'
  '<LinearLayout android:orientation="vertical" android:padding="16dp" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" android:gravity="center_vertical" ' + LP + '>'
  '<TextView android:id="@+id/btnBack" android:text="←" android:textSize="22sp" android:textColor="@color/text_primary" android:layout_width="wrap_content" android:layout_height="wrap_content" android:paddingRight="14dp"/>'
  '<LinearLayout android:orientation="vertical" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<TextView android:text="Cash și bonuri" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvCashDate" android:text="" android:textColor="@color/text_secondary" android:textSize="12sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:orientation="horizontal" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<LinearLayout android:orientation="vertical" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<TextView android:text="ÎN MÂNĂ" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvCashInHand" android:text="0" android:textColor="@color/accent_green" android:textSize="26sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:text="lei cash" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<View android:background="@color/card_stroke" android:layout_width="1px" android:layout_height="match_parent" android:layout_marginLeft="10dp" android:layout_marginRight="10dp"/>'
  '<LinearLayout android:orientation="vertical" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content">'
  '<TextView android:text="ÎN APLICAȚIE" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvCashInApp" android:text="0" android:textColor="@color/text_primary" android:textSize="26sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:text="lei, după comision" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<LinearLayout android:orientation="horizontal" ' + LP + '>'
  '<TextView android:text="Ai câștigat azi" android:textColor="@color/text_primary" android:textSize="14sp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<TextView android:id="@+id/tvCashTotal" android:text="0 lei" android:textColor="@color/accent_green" android:textSize="18sp" android:textStyle="bold" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout>'
  '<ProgressBar android:id="@+id/pbCashSplit" style="?android:attr/progressBarStyleHorizontal" android:max="100" android:progress="0" android:layout_marginTop="10dp" android:layout_width="match_parent" android:layout_height="10dp"/>'
  '<LinearLayout android:orientation="horizontal" android:layout_marginTop="6dp" ' + LP + '>'
  '<TextView android:text="● în mână" android:textColor="@color/accent_green" android:textSize="11sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '<TextView android:text="● în aplicație" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_marginLeft="16dp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout>'
  '<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="10dp" ' + LP + '>'
  '<TextView android:text="La final de zi" android:textColor="@color/text_primary" android:textSize="15sp" android:textStyle="bold" ' + LP + '/>'
  '<TextView android:id="@+id/tvCashRecon" android:text="" android:textColor="@color/text_primary" android:textSize="13sp" android:layout_marginTop="6dp" android:lineSpacingExtra="2dp" ' + LP + '/>'
  '<TextView android:id="@+id/tvCashLink" android:text="Vezi cursele cash ›" android:textColor="@color/accent_green" android:textStyle="bold" android:textSize="13sp" android:layout_marginTop="10dp" ' + LP + '/>'
  '</LinearLayout></LinearLayout></ScrollView>')

w('app/src/main/res/layout/activity_fuel.xml',
  '<?xml version="1.0" encoding="utf-8"?>\n'
  '<ScrollView ' + NS + ' android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/bg_gradient">'
  '<LinearLayout android:orientation="vertical" android:padding="16dp" ' + LP + '>'
  '<TextView android:text="Alimentări și consum real" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" android:layout_marginBottom="10dp" ' + LP + '/>'
  '<TextView android:text="Alimentează plin și notează kilometrajul bordului." android:textColor="@color/text_secondary" android:textSize="12sp" android:layout_marginBottom="10dp" ' + LP + '/>'
  '<EditText android:id="@+id/etOdo" android:hint="Kilometraj bord (km)" android:inputType="numberDecimal" android:textColor="@color/text_primary" android:textColorHint="@color/text_secondary" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginBottom="8dp" ' + LP + '/>'
  '<EditText android:id="@+id/etLiters" android:hint="Litri alimentați" android:inputType="numberDecimal" android:textColor="@color/text_primary" android:textColorHint="@color/text_secondary" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginBottom="8dp" ' + LP + '/>'
  '<EditText android:id="@+id/etPriceL" android:hint="Preț pe litru (RON)" android:inputType="numberDecimal" android:textColor="@color/text_primary" android:textColorHint="@color/text_secondary" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginBottom="8dp" ' + LP + '/>'
  '<Button android:id="@+id/btnAddFuel" android:text="SALVEAZĂ" android:background="@drawable/rounded_green" android:textColor="#FFFFFF" android:textStyle="bold" ' + LP + '/>'
  '<TextView android:id="@+id/tvFuelInfo" android:textSize="13sp" android:textColor="@color/text_primary" android:fontFamily="monospace" android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginTop="14dp" android:lineSpacingExtra="3dp" ' + LP + '/>'
  '<Button android:id="@+id/btnApplyFuel" android:text="APLICĂ ÎN SETĂRI" android:background="@drawable/rounded_purple" android:textColor="#FFFFFF" android:textStyle="bold" android:layout_marginTop="12dp" ' + LP + '/>'
  '<Button android:id="@+id/btnClearFuel" android:text="Șterge istoricul" android:background="@drawable/rounded_red" android:textColor="#FFFFFF" android:textStyle="bold" android:layout_marginTop="8dp" ' + LP + '/>'
  '</LinearLayout></ScrollView>')

VITEMS = [('etRca','RCA'),('etRcaPers','RCA Persoane'),('etRcaBag','RCA Bagaje'),('etItp','ITP'),
          ('etStingator','Stingător'),('etTrusa','Trusă Medicală'),('etCopie','Copie Conformă'),
          ('etEcusoane','Ecusoane'),('etFisa','Fișă Medicală')]
vbody = ''.join(
    f'<EditText android:id="@+id/{i}" android:hint="{l}" android:inputType="none" android:focusable="false" '
    f'android:clickable="true" android:textColor="@color/text_primary" android:textColorHint="@color/text_secondary" '
    f'android:background="@drawable/card_bg" android:padding="14dp" android:layout_marginBottom="8dp" {LP}/>'
    for i, l in VITEMS)

w('app/src/main/res/layout/activity_vehicle.xml',
  '<?xml version="1.0" encoding="utf-8"?>\n'
  '<ScrollView ' + NS + ' android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/bg_gradient">'
  '<LinearLayout android:orientation="vertical" android:padding="16dp" ' + LP + '>'
  '<TextView android:text="Alerte Expirare" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" android:layout_marginBottom="10dp" ' + LP + '/>'
  + vbody +
  '<LinearLayout android:orientation="horizontal" android:layout_marginTop="10dp" ' + LP + '>'
  '<Button android:id="@+id/btnSaveVehicle" android:text="SALVEAZĂ" android:background="@drawable/rounded_green" android:textColor="#FFFFFF" android:textStyle="bold" android:layout_marginRight="4dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '<Button android:id="@+id/btnResetVehicle" android:text="RESET" android:background="@drawable/rounded_red" android:textColor="#FFFFFF" android:textStyle="bold" android:layout_marginLeft="4dp" android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content"/>'
  '</LinearLayout></LinearLayout></ScrollView>')

SFIELDS = [('etFuelPrice','Preț benzină (RON/L)'),('etConsumption','Consum (L/100km)'),
           ('etCommission','Comision (%)'),('etExtraCost','Uzură (RON/km)'),
           ('etFixedDaily','Cheltuieli fixe (RON / zi lucrată)'),('etGoal','Obiectiv zilnic net (RON)'),
           ('etGoalHours','Ore țintă pe zi'),('etMinPerKm','Prag minim RON/km'),
           ('etMinPerHour','Prag minim RON/oră'),('etLongPickup','Preluare lungă de la (km)'),
           ('etMinPerKmLong','Prag RON/km pentru preluare lungă'),('etAvgSpeed','Viteză medie (km/h)')]
sbody = ''.join(
    f'<LinearLayout android:orientation="vertical" android:background="@drawable/card_bg" android:padding="12dp" '
    f'android:layout_marginBottom="8dp" {LP}>'
    f'<TextView android:text="{l}" android:textColor="@color/text_secondary" android:textSize="11sp" android:layout_width="wrap_content" android:layout_height="wrap_content"/>'
    f'<EditText android:id="@+id/{i}" android:inputType="numberDecimal" android:textColor="@color/text_primary" '
    f'android:textSize="17sp" android:textStyle="bold" android:background="@null" {LP}/></LinearLayout>'
    for i, l in SFIELDS)

# Settings: adaug buton Export CSV
w('app/src/main/res/layout/activity_settings.xml',
  '<?xml version="1.0" encoding="utf-8"?>\n'
  '<ScrollView ' + NS + ' android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/bg_gradient">'
  '<LinearLayout android:orientation="vertical" android:padding="16dp" ' + LP + '>'
  '<TextView android:text="Setări" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" android:layout_marginBottom="12dp" ' + LP + '/>'
  + sbody +
  '<Button android:id="@+id/btnTts" android:text="Anunț vocal" android:background="@drawable/rounded_purple" android:textColor="#FFFFFF" android:textStyle="bold" android:layout_marginTop="10dp" ' + LP + '/>'
  '<Button android:id="@+id/btnTheme" android:text="Temă" android:background="@drawable/rounded_orange" android:textColor="#FFFFFF" android:textStyle="bold" android:layout_marginTop="8dp" ' + LP + '/>'
  '<Button android:id="@+id/btnExport" android:text="Export CSV (backup)" android:background="@drawable/rounded_blue" android:textColor="#FFFFFF" android:textStyle="bold" android:layout_marginTop="8dp" ' + LP + '/>'
  '<Button android:id="@+id/btnSave" android:text="SALVEAZĂ" android:background="@drawable/rounded_green" android:textColor="#FFFFFF" android:textStyle="bold" android:layout_marginTop="16dp" ' + LP + '/>'
  '</LinearLayout></ScrollView>')

w('app/src/main/res/drawable/rounded_blue.xml', '''
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#2196F3"/><corners android:radius="28dp"/>
</shape>
''')# ========== APP ==========
w('app/src/main/java/ro/profitride/App.kt', r'''
package ro.profitride
import android.app.Application
import android.content.Context
import androidx.appcompat.app.AppCompatDelegate

class App : Application() {
    override fun onCreate() { super.onCreate(); applyTheme(this) }
    companion object {
        fun applyTheme(ctx: Context) {
            val m = ctx.getSharedPreferences("cfg", Context.MODE_PRIVATE).getInt("themeMode", 0)
            AppCompatDelegate.setDefaultNightMode(when (m) {
                1 -> AppCompatDelegate.MODE_NIGHT_NO
                2 -> AppCompatDelegate.MODE_NIGHT_YES
                else -> AppCompatDelegate.MODE_NIGHT_FOLLOW_SYSTEM
            })
        }
    }
}
''')

# ========== OFFER PARSER ==========
w('app/src/main/java/ro/profitride/OfferParser.kt', r'''
package ro.profitride

object OfferParser {
    data class Offer(
        val priceRon: Float,
        val pickupKm: Float,
        val tripKm: Float,
        val pickupMinutes: Int,
        val tripMinutes: Int,
        val platform: String = "BOLT",
        val paymentType: String = "card",
        val routeFrom: String = "",
        val routeTo: String = "",
        val isPriority: Boolean = false
    )

    private val PRICE_LBL = Regex("""(\d+(?:[.,]\d{1,2})?)\s*(?:RON|lei)""", RegexOption.IGNORE_CASE)
    private val PRICE_ANY = Regex("""(\d+(?:[.,]\d{1,2})?)""")
    private val KM_RE = Regex("""(\d+(?:[.,]\d+)?)\s*km""", RegexOption.IGNORE_CASE)
    private val MIN_RE = Regex("""(\d+)\s*min""", RegexOption.IGNORE_CASE)
    private val ROUTE_ARROW = Regex("""([A-ZĂÂÎȘȚ][\p{L}\s\-']{2,30})\s*(?:→|->|—>)\s*([A-ZĂÂÎȘȚ][\p{L}\s\-']{2,30})""")
    private val ROUTE_FROM = Regex("""\bdin\s+([A-ZĂÂÎȘȚ][\p{L}\s\-']{2,30})""")
    private val ROUTE_TO = Regex("""\bla\s+([A-ZĂÂÎȘȚ][\p{L}\s\-']{2,30})""")
    private val PRIORITY_HINT = Regex("""\bpriority\b|prioritate""", RegexOption.IGNORE_CASE)

    fun parse(text: String, avgSpeed: Float = 25f): Offer? {
        return try {
            val kmMatches = KM_RE.findAll(text).toList()
            val kms = kmMatches.mapNotNull { it.groupValues[1].replace(',', '.').toFloatOrNull() }
            if (kms.isEmpty()) return null
            val minMatches = MIN_RE.findAll(text).toList()
            val mins = minMatches.mapNotNull { it.groupValues[1].toIntOrNull() }
            val anchor = kmMatches.first().range.first
            val price = findPrice(text, anchor) ?: return null

            var pk = 0f; var tk = 0f
            if (kms.size >= 2) { pk = kms[0]; tk = kms[1] } else tk = kms[0]

            var pm = 0; var tm = 0
            if (mins.size >= 2) { pm = mins[0]; tm = mins[1] } else if (mins.size == 1) tm = mins[0]
            if (tm == 0) tm = ((tk / avgSpeed) * 60).toInt()
            if (pm == 0) pm = ((pk / avgSpeed) * 60).toInt()

            val payType = detectPayment(text)
            val (from, to) = detectRoute(text)
            val priority = PRIORITY_HINT.containsMatchIn(text)

            Offer(price, pk, tk, pm, tm, "BOLT", payType, from, to, priority)
        } catch (_: Throwable) { null }
    }

    private fun detectPayment(text: String): String {
        val l = text.lowercase()
        return when {
            l.contains("cash") || l.contains("numerar") ||
            l.contains("plată cash") || l.contains("plata cash") ||
            l.contains("încasează numerar") || l.contains("incaseaza numerar") ||
            l.contains("încasează plata") || l.contains("incaseaza plata") ||
            l.contains("va plăti numerar") || l.contains("va plati numerar") ||
            l.contains("colectează numerar") || l.contains("colecteaza numerar") -> "cash"
            l.contains("card") || l.contains("în aplicație") || l.contains("in aplicatie") ||
            l.contains("bon") || l.contains("plată card") || l.contains("plata card") -> "card"
            else -> "unknown"
        }
    }

    private fun detectRoute(text: String): Pair<String, String> {
        ROUTE_ARROW.find(text)?.let { m ->
            return Pair(clean(m.groupValues[1]), clean(m.groupValues[2]))
        }
        val from = ROUTE_FROM.find(text)?.groupValues?.getOrNull(1)?.let { clean(it) } ?: ""
        val to = ROUTE_TO.find(text)?.groupValues?.getOrNull(1)?.let { clean(it) } ?: ""
        return Pair(from, to)
    }

    private fun clean(s: String): String = s.trim().replace(Regex("\\s+"), " ").take(30)

    private fun findPrice(text: String, anchor: Int): Float? {
        val labeled = PRICE_LBL.findAll(text).mapNotNull { m ->
            val v = m.groupValues[1].replace(',', '.').toFloatOrNull() ?: return@mapNotNull null
            if (v !in 3f..2000f) return@mapNotNull null
            Pair(v, m.range.first)
        }.toList()
        if (labeled.isNotEmpty()) return labeled.minByOrNull { Math.abs(it.second - anchor) }?.first

        return PRICE_ANY.findAll(text).mapNotNull { m ->
            val v = m.groupValues[1]
            val after = text.substring(m.range.last + 1).take(6).lowercase().trim()
            if (after.startsWith("km") || after.startsWith("min") || after.startsWith("ron")) null
            else v.replace(',', '.').toFloatOrNull()?.let { Pair(it, m.range.first) }
        }.filter { it.first in 5f..500f }.minByOrNull { Math.abs(it.second - anchor) }?.first
    }

    fun platformFor(pkg: String): String = when {
        pkg.startsWith("ee.mtakso") -> "BOLT"
        pkg.startsWith("com.ubercab") -> "UBER"
        else -> "ALTA"
    }
}
''')

# ========== CALC ==========
w('app/src/main/java/ro/profitride/Calc.kt', r'''
package ro.profitride
import android.content.Context
import android.graphics.Color

object Calc {
    val GREEN = Color.parseColor("#00E676")
    val BLUE = Color.parseColor("#00B0FF")
    val AMBER = Color.parseColor("#FFC107")
    val RED = Color.parseColor("#FF5252")
    val GRAY = Color.parseColor("#5A6A63")

    data class Result(
        val text: String, val color: Int, val label: String, val level: Int,
        val grossPerKm: Float, val grossPerHour: Float,
        val netProfit: Float, val netAfterCommission: Float,
        val commission: Float, val fuelCost: Float, val wearCost: Float,
        val expPersonal: Float, val totalExpenses: Float,
        val totalKm: Float, val totalMin: Int,
        val priceRon: Float, val grossRon: Float,
        val speech: String, val longPickup: Boolean, val platform: String,
        val paymentType: String
    )

    fun compute(ctx: Context, o: OfferParser.Offer): Result {
        val p = ctx.getSharedPreferences("cfg", Context.MODE_PRIVATE)
        val fuel = p.getFloat("fuelPrice", 7.5f)
        val cons = p.getFloat("consumption", 7f)
        val comRate = p.getFloat("commission", 20f).coerceIn(0f, 90f)
        val extra = p.getFloat("extraCost", 0.5f)
        val minKm = p.getFloat("minPerKm", 2.5f)
        val minHour = p.getFloat("minPerHour", 60f)
        val longPick = p.getFloat("longPickupKm", 4f)
        val minKmLong = p.getFloat("minPerKmLong", 3f)

        val totalKm = o.pickupKm + o.tripKm
        val totalMin = o.pickupMinutes + o.tripMinutes

        val com = if (comRate > 0f && comRate < 100f) o.priceRon * comRate / (100f - comRate) else 0f
        val grossRon = o.priceRon + com

        val grossPerKm = if (totalKm > 0f) o.priceRon / totalKm else 0f
        val grossPerHour = if (totalMin > 0) o.priceRon / (totalMin / 60f) else 0f
        val fuelCost = totalKm / 100f * cons * fuel
        val wearCost = totalKm * extra
        val expPersonal = fuelCost + wearCost
        val netProfit = o.priceRon - expPersonal
        val totalExp = com + expPersonal

        val isLong = longPick > 0f && o.pickupKm >= longPick
        val minEff = if (isLong) maxOf(minKm, minKmLong) else minKm
        val lvKm = when { grossPerKm >= minEff * 1.2f -> 2; grossPerKm >= minEff -> 1; else -> 0 }
        val lvH = if (totalMin <= 0 || minHour <= 0f) 2 else when {
            grossPerHour >= minHour * 1.2f -> 2; grossPerHour >= minHour -> 1; else -> 0
        }
        val level = minOf(lvKm, lvH)
        val label = when (level) { 2 -> "PROFITABIL"; 1 -> "MEDIU"; else -> "NEPROFITABIL" }
        val color = when (level) { 2 -> GREEN; 1 -> AMBER; else -> RED }

        val kmLine = if (totalMin > 0) "%.1f km · %d min".format(totalKm, totalMin)
                     else "%.1f km".format(totalKm)
        val text = "[%s]\n%.2f RON/km\n%s\n%.2f RON (net)".format(label, grossPerKm, kmLine, o.priceRon)
        val speech = when (level) {
            2 -> "Profitabil. %.1f lei pe km.".format(grossPerKm)
            1 -> "Mediu."
            else -> "Neprofitabil."
        }
        return Result(text, color, label, level, grossPerKm, grossPerHour,
            netProfit, o.priceRon, com, fuelCost, wearCost, expPersonal, totalExp,
            totalKm, totalMin, o.priceRon, grossRon, speech, isLong, o.platform, o.paymentType)
    }
}
''')

# ========== TRIPS (cu cache TTL, matchInProgress, tax, unknown screens) ==========
w('app/src/main/java/ro/profitride/Trips.kt', r'''
package ro.profitride
import android.content.Context
import java.util.Calendar

object Trips {
    const val ST_COMPLETED = "COMPLETED"
    const val ST_IN_PROGRESS = "IN_PROGRESS"
    const val ST_UNCERTAIN = "UNCERTAIN"
    const val ST_NOT_DONE = "NOT_DONE"
    const val ST_CANCELLED = "CANCELLED"

    const val PAY_CASH = "cash"
    const val PAY_CARD = "card"
    const val PAY_UNKNOWN = "unknown"

    const val STALE_IN_PROGRESS_MS = 4L * 60 * 60 * 1000L
    private const val CACHE_TTL_MS = 5000L
    private const val MAX_REJECTED = 200_000L
    private const val MAX_UNKNOWN = 500_000L

    // Cache pentru readAll (cel mai mare câștig de baterie)
    private var cacheList: List<Trip> = emptyList()
    private var cacheBad: Int = 0
    private var cacheAt: Long = 0L
    private var cacheCtx: Context? = null

    private fun invalidateCache() {
        cacheAt = 0L
    }

    private fun readAllCached(ctx: Context): List<Trip> {
        val now = System.currentTimeMillis()
        if (cacheCtx === ctx && now - cacheAt < CACHE_TTL_MS) return cacheList
        val (list, bad) = readAllFresh(ctx)
        cacheList = list
        cacheBad = bad
        cacheAt = now
        cacheCtx = ctx
        return list
    }

    data class Trip(
        val line: Int,
        val ts: Long,
        val price: Float,
        val pk: Float, val tk: Float,
        val gross: Float,
        val min: Float, val exp: Float, val net: Float,
        val com: Float, val fuel: Float, val wear: Float,
        val platform: String = "BOLT", val offerTs: Long = 0L,
        val paymentType: String = PAY_CARD,
        val status: String = ST_COMPLETED,
        val offerPrice: Float = 0f,
        val routeFrom: String = "",
        val routeTo: String = "",
        val isPriority: Boolean = false
    ) {
        val grossRon: Float get() = price + com
        val totalKm: Float get() = pk + tk
        val completed: Boolean get() = status == ST_COMPLETED
        val cash: Boolean get() = paymentType == PAY_CASH
        val inProgress: Boolean get() = status == ST_IN_PROGRESS
        val uncertain: Boolean get() = status == ST_UNCERTAIN
        val dead: Boolean get() = status == ST_NOT_DONE || status == ST_CANCELLED
    }

    data class Stats(
        val count: Int, val rev: Float, val net: Float, val fixed: Float,
        val netAfterFixed: Float, val km: Float, val min: Float,
        val revH: Float, val days: Int,
        val cashGross: Float, val appBalance: Float,
        val cashNet: Float, val cardNet: Float, val cashCom: Float
    )
    data class PlatformStats(val count: Int, val rev: Float, val net: Float, val km: Float)
    data class Rej(val ts: Long, val price: Float, val km: Float, val net: Float, val good: Boolean)
    data class LevelCounts(val profitable: Int, val medium: Int, val unprofitable: Int) {
        val total: Int get() = profitable + medium + unprofitable
    }

    private fun readAllFresh(ctx: Context): Pair<List<Trip>, Int> {
        val out = ArrayList<Trip>()
        var bad = 0
        try {
            ctx.openFileInput("offers.csv").bufferedReader().useLines { lines ->
                lines.forEachIndexed { i, raw ->
                    val t = raw.trim()
                    if (t.isEmpty()) return@forEachIndexed
                    val p = t.split(",")
                    val ts = p.getOrNull(0)?.toLongOrNull()
                    if (p.size < 8 || ts == null) { bad++; return@forEachIndexed }

                    fun f(k: Int, def: Float = 0f): Float =
                        p.getOrNull(k)?.toFloatOrNull() ?: def

                    val platform = p.getOrNull(11)?.takeIf { it.isNotBlank() } ?: "BOLT"
                    val offerTs = p.getOrNull(12)?.toLongOrNull() ?: ts

                    val isV2 = p.size >= 19
                    val priceNet: Float
                    val offerPrice: Float
                    val paymentType: String
                    val status: String
                    val routeFrom: String
                    val routeTo: String
                    val isPriority: Boolean

                    if (isV2) {
                        priceNet = f(1)
                        paymentType = p[13].ifBlank { PAY_CARD }
                        status = p[14].ifBlank { ST_COMPLETED }
                        offerPrice = f(15, priceNet)
                        routeFrom = p[16]
                        routeTo = p[17]
                        isPriority = p[18] == "1"
                    } else {
                        val offer = f(1)
                        val comOld = f(8)
                        priceNet = offer - comOld
                        offerPrice = offer
                        paymentType = PAY_CARD
                        status = ST_COMPLETED
                        routeFrom = ""
                        routeTo = ""
                        isPriority = false
                    }

                    out.add(Trip(
                        i, ts, priceNet, f(2), f(3), f(4), f(5), f(6), f(7),
                        f(8), f(9), f(10), platform, offerTs,
                        paymentType, status, offerPrice, routeFrom, routeTo, isPriority
                    ))
                }
            }
        } catch (_: Exception) {}
        return Pair(out, bad)
    }

    fun readAll(ctx: Context): Pair<List<Trip>, Int> {
        val list = readAllCached(ctx)
        return Pair(list, cacheBad)
    }

    fun append(ctx: Context, t: Trip): Boolean {
        return try {
            val line = buildString {
                append(t.ts).append(',')
                append(t.price).append(',')
                append(t.pk).append(',')
                append(t.tk).append(',')
                append(t.gross).append(',')
                append(t.min).append(',')
                append(t.exp).append(',')
                append(t.net).append(',')
                append(t.com).append(',')
                append(t.fuel).append(',')
                append(t.wear).append(',')
                append(t.platform).append(',')
                append(t.offerTs).append(',')
                append(t.paymentType).append(',')
                append(t.status).append(',')
                append(t.offerPrice).append(',')
                append(t.routeFrom.replace(",", " ")).append(',')
                append(t.routeTo.replace(",", " ")).append(',')
                append(if (t.isPriority) "1" else "0")
            }
            ctx.openFileOutput("offers.csv", Context.MODE_APPEND).bufferedWriter().use { it.appendLine(line) }
            invalidateCache()
            true
        } catch (_: Exception) { false }
    }

    private fun findLine(ctx: Context, matchTs: Long, tolerance: Long = 5000L): Pair<MutableList<String>, Int>? {
        return try {
            val lines = ctx.openFileInput("offers.csv").bufferedReader().use { it.readLines() }.toMutableList()
            var matched = -1
            var bestDiff = Long.MAX_VALUE
            for (i in lines.indices) {
                val parts = lines[i].split(",")
                if (parts.size < 8) continue
                val ts = parts[0].toLongOrNull() ?: continue
                val diff = Math.abs(ts - matchTs)
                if (diff < bestDiff && diff < tolerance) { bestDiff = diff; matched = i }
            }
            if (matched < 0) null else Pair(lines, matched)
        } catch (_: Exception) { null }
    }

    fun updatePrice(ctx: Context, matchTs: Long, newNet: Float): Boolean {
        if (newNet <= 0f) return false
        val found = findLine(ctx, matchTs) ?: return false
        return try {
            val (lines, idx) = found
            val parts = lines[idx].split(",").toMutableList()
            while (parts.size < 19) parts.add("")

            val pk = parts[2].toFloatOrNull() ?: 0f
            val tk = parts[3].toFloatOrNull() ?: 0f
            val totalKm = pk + tk
            val fuel = parts[9].toFloatOrNull() ?: 0f
            val wear = parts[10].toFloatOrNull() ?: 0f
            val exp = fuel + wear
            val net = newNet - exp
            val gpk = if (totalKm > 0f) newNet / totalKm else 0f

            parts[1] = newNet.toString()
            parts[4] = gpk.toString()
            parts[6] = exp.toString()
            parts[7] = net.toString()
            lines[idx] = parts.joinToString(",")
            ctx.openFileOutput("offers.csv", Context.MODE_PRIVATE).bufferedWriter().use { w ->
                lines.forEach { w.appendLine(it) }
            }
            invalidateCache()
            true
        } catch (_: Exception) { false }
    }

    fun updateStatus(ctx: Context, matchTs: Long, newStatus: String): Boolean {
        val found = findLine(ctx, matchTs) ?: return false
        return try {
            val (lines, idx) = found
            val parts = lines[idx].split(",").toMutableList()
            while (parts.size < 19) parts.add("")
            parts[14] = newStatus
            lines[idx] = parts.joinToString(",")
            ctx.openFileOutput("offers.csv", Context.MODE_PRIVATE).bufferedWriter().use { w ->
                lines.forEach { w.appendLine(it) }
            }
            invalidateCache()
            true
        } catch (_: Exception) { false }
    }

    fun updatePaymentType(ctx: Context, matchTs: Long, payType: String): Boolean {
        val found = findLine(ctx, matchTs) ?: return false
        return try {
            val (lines, idx) = found
            val parts = lines[idx].split(",").toMutableList()
            while (parts.size < 19) parts.add("")
            parts[13] = payType
            lines[idx] = parts.joinToString(",")
            ctx.openFileOutput("offers.csv", Context.MODE_PRIVATE).bufferedWriter().use { w ->
                lines.forEach { w.appendLine(it) }
            }
            invalidateCache()
            true
        } catch (_: Exception) { false }
    }

    fun updateCom(ctx: Context, matchTs: Long, newCom: Float): Boolean {
        val found = findLine(ctx, matchTs) ?: return false
        return try {
            val (lines, idx) = found
            val parts = lines[idx].split(",").toMutableList()
            while (parts.size < 19) parts.add("")
            parts[8] = newCom.toString()
            lines[idx] = parts.joinToString(",")
            ctx.openFileOutput("offers.csv", Context.MODE_PRIVATE).bufferedWriter().use { w ->
                lines.forEach { w.appendLine(it) }
            }
            invalidateCache()
            true
        } catch (_: Exception) { false }
    }

    fun cleanupStaleInProgress(ctx: Context): Int {
        return try {
            val now = System.currentTimeMillis()
            val lines = ctx.openFileInput("offers.csv").bufferedReader().use { it.readLines() }.toMutableList()
            var modified = 0
            for (i in lines.indices) {
                val parts = lines[i].split(",").toMutableList()
                if (parts.size < 19) continue
                val status = parts[14]
                if (status != ST_IN_PROGRESS) continue
                val ts = parts[0].toLongOrNull() ?: continue
                val age = now - ts
                if (age < STALE_IN_PROGRESS_MS) continue
                parts[14] = ST_COMPLETED
                val curPrice = parts[1].toFloatOrNull() ?: 0f
                if (curPrice <= 0f) {
                    val offerP = parts[15].toFloatOrNull() ?: 0f
                    if (offerP > 0f) {
                        parts[1] = offerP.toString()
                        val pk = parts[2].toFloatOrNull() ?: 0f
                        val tk = parts[3].toFloatOrNull() ?: 0f
                        val totalKm = pk + tk
                        if (totalKm > 0f) parts[4] = (offerP / totalKm).toString()
                    }
                }
                lines[i] = parts.joinToString(",")
                modified++
            }
            if (modified > 0) {
                ctx.openFileOutput("offers.csv", Context.MODE_PRIVATE).bufferedWriter().use { w ->
                    lines.forEach { w.appendLine(it) }
                }
                invalidateCache()
            }
            modified
        } catch (_: Exception) { 0 }
    }

    fun lastInProgress(ctx: Context): Trip? {
        val all = readAllCached(ctx).filter { it.status == ST_IN_PROGRESS }
        return all.maxByOrNull { it.ts }
    }

    fun firstInProgress(ctx: Context): Trip? {
        val all = readAllCached(ctx).filter { it.status == ST_IN_PROGRESS }
        return all.minByOrNull { it.ts }
    }

    /**
     * Match intelligent: dacă sunt 2+ curse IN_PROGRESS și vine o finalizare cu prețul X,
     * alegem cursa cu prețul cel mai apropiat de X. Altfel, cea mai veche.
     */
    fun matchInProgress(ctx: Context, parsedPrice: Float?): Trip? {
        val all = readAllCached(ctx).filter { it.status == ST_IN_PROGRESS }
        if (all.isEmpty()) return null
        if (all.size == 1) return all[0]
        if (parsedPrice != null && parsedPrice > 0f) {
            val byPrice = all.filter { Math.abs(it.price - parsedPrice) < 0.1f }
            if (byPrice.isNotEmpty()) return byPrice.minByOrNull { it.ts }
        }
        return all.minByOrNull { it.ts }
    }

    fun deleteLine(ctx: Context, line: Int): Boolean {
        return try {
            val lines = ctx.openFileInput("offers.csv").bufferedReader().use { it.readLines() }.toMutableList()
            if (line !in lines.indices) return false
            lines.removeAt(line)
            ctx.openFileOutput("offers.csv", Context.MODE_PRIVATE).bufferedWriter().use { w ->
                lines.forEach { w.appendLine(it) }
            }
            invalidateCache()
            true
        } catch (_: Exception) { false }
    }

    fun deleteByTs(ctx: Context, matchTs: Long): Boolean {
        val found = findLine(ctx, matchTs) ?: return false
        return deleteLine(ctx, found.second)
    }

    fun readRejected(ctx: Context, since: Long): List<Rej> {
        val out = ArrayList<Rej>()
        try {
            ctx.openFileInput("rejected.csv").bufferedReader().useLines { lines ->
                lines.forEach { raw ->
                    val p = raw.trim().split(",")
                    val ts = p.getOrNull(0)?.toLongOrNull() ?: return@forEach
                    if (p.size < 8 || ts < since) return@forEach
                    out.add(Rej(ts,
                        p[1].toFloatOrNull() ?: 0f,
                        (p[2].toFloatOrNull() ?: 0f) + (p[3].toFloatOrNull() ?: 0f),
                        p[6].toFloatOrNull() ?: 0f,
                        p[7] == "1"))
                }
            }
        } catch (_: Exception) {}
        return out
    }

    /** Colector de ecrane necunoscute — pentru a descoperi patterns Bolt/Uber noi */
    fun addUnknownScreen(ctx: Context, raw: String) {
        try {
            val f = java.io.File(ctx.filesDir, "unknown_screens.txt")
            if (f.exists() && f.length() > MAX_UNKNOWN) return
            val clean = raw.replace(Regex("\\s+"), " ").trim().take(600)
            if (clean.length < 20) return
            // Dedup simplu: comparăm cu ultima linie
            val lastLine = try { f.readLines().lastOrNull() ?: "" } catch (_: Exception) { "" }
            val hash = clean.hashCode()
            if (lastLine.startsWith("#$hash")) return
            f.appendText("#$hash ${System.currentTimeMillis()}\n$clean\n\n")
        } catch (_: Throwable) {}
    }

    fun startOf(period: String): Long {
        val c = Calendar.getInstance()
        c.set(Calendar.HOUR_OF_DAY, 0); c.set(Calendar.MINUTE, 0)
        c.set(Calendar.SECOND, 0); c.set(Calendar.MILLISECOND, 0)
        when (period) {
            "WEEK" -> c.set(Calendar.DAY_OF_WEEK, c.firstDayOfWeek)
            "MONTH" -> c.set(Calendar.DAY_OF_MONTH, 1)
            "YEAR" -> c.set(Calendar.DAY_OF_YEAR, 1)
        }
        return c.timeInMillis
    }

    fun effStart(ctx: Context, period: String): Long =
        maxOf(startOf(period), ctx.getSharedPreferences("cfg", Context.MODE_PRIVATE).getLong("reset_$period", 0L))

    fun dayKey(ts: Long): Int {
        val c = Calendar.getInstance(); c.timeInMillis = ts
        return c.get(Calendar.YEAR) * 1000 + c.get(Calendar.DAY_OF_YEAR)
    }

    fun stats(ctx: Context, period: String): Stats {
        val eff = effStart(ctx, period)
        val all = readAllCached(ctx).filter { it.ts >= eff && it.completed }
        val fixedDay = ctx.getSharedPreferences("cfg", Context.MODE_PRIVATE).getFloat("fixedDaily", 0f)

        var rev = 0f; var net = 0f; var km = 0f; var min = 0f; var revH = 0f
        var cashGross = 0f; var cashNet = 0f; var cardNet = 0f; var cashCom = 0f

        for (t in all) {
            rev += t.price
            net += t.net
            km += t.pk + t.tk
            if (t.min > 0f) { min += t.min; revH += t.price }
            if (t.cash) {
                cashGross += (t.price + t.com)
                cashNet += t.price
                cashCom += t.com
            } else {
                cardNet += t.price
            }
        }
        val appBalance = cardNet - cashCom
        val days = all.map { dayKey(it.ts) }.toSet().size
        val fixed = fixedDay * days
        return Stats(all.size, rev, net, fixed, net - fixed, km, min, revH, days,
            cashGross, appBalance, cashNet, cardNet, cashCom)
    }

    fun platformStats(ctx: Context, period: String): Map<String, PlatformStats> {
        val eff = effStart(ctx, period)
        val all = readAllCached(ctx).filter { it.ts >= eff && it.completed }
        fun agg(pl: String): PlatformStats {
            val f = all.filter { it.platform.equals(pl, ignoreCase = true) }
            return PlatformStats(
                f.size,
                f.sumOf { it.price.toDouble() }.toFloat(),
                f.sumOf { it.net.toDouble() }.toFloat(),
                f.sumOf { (it.pk + it.tk).toDouble() }.toFloat()
            )
        }
        return mapOf("BOLT" to agg("BOLT"), "UBER" to agg("UBER"))
    }

    fun hourlyToday(ctx: Context): FloatArray {
        val eff = startOf("DAY")
        val all = readAllCached(ctx).filter { it.ts >= eff && it.completed }
        val out = FloatArray(24)
        val c = Calendar.getInstance()
        for (t in all) { c.timeInMillis = t.ts; out[c.get(Calendar.HOUR_OF_DAY)] += t.price }
        return out
    }

    data class TimeSplit(val cuClientMin: Float, val faraClientMin: Float, val elapsedMin: Float, val firstTs: Long?)

    fun timeSplitToday(ctx: Context): TimeSplit {
        val eff = startOf("DAY")
        val all = readAllCached(ctx).filter { it.ts >= eff && it.completed }.sortedBy { it.ts }
        if (all.isEmpty()) return TimeSplit(0f, 0f, 0f, null)
        val firstTs = all.first().offerTs.takeIf { it > 0 } ?: all.first().ts
        val elapsed = ((System.currentTimeMillis() - firstTs) / 60000f).coerceAtLeast(0f)
        val cuClient = all.sumOf { it.min.toDouble() }.toFloat()
        val faraClient = (elapsed - cuClient).coerceAtLeast(0f)
        return TimeSplit(cuClient, faraClient, elapsed, firstTs)
    }

    fun dailyNetForMonth(ctx: Context, monthStart: Long, monthEnd: Long): Map<Int, Float> {
        val all = readAllCached(ctx).filter { it.ts >= monthStart && it.ts < monthEnd && it.completed }
        val c = Calendar.getInstance()
        val out = HashMap<Int, Float>()
        for (t in all) { c.timeInMillis = t.ts; val d = c.get(Calendar.DAY_OF_MONTH); out[d] = (out[d] ?: 0f) + t.price }
        return out
    }

    fun daysWorkedInPeriod(ctx: Context, period: String): Set<Int> {
        val eff = effStart(ctx, period)
        return readAllCached(ctx).filter { it.ts >= eff && it.completed }.map { dayKey(it.ts) }.toSet()
    }

    fun bestTripToday(ctx: Context): Trip? {
        val eff = startOf("DAY")
        return readAllCached(ctx).filter { it.ts >= eff && it.completed && it.price > 0f }
            .maxByOrNull { it.price }
    }

    fun lastTripToday(ctx: Context): Trip? {
        val eff = startOf("DAY")
        return readAllCached(ctx).filter { it.ts >= eff && !it.dead }.maxByOrNull { it.ts }
    }

    fun cashTripsToday(ctx: Context): List<Trip> {
        val eff = startOf("DAY")
        return readAllCached(ctx).filter { it.ts >= eff && it.cash && it.completed }
    }

    fun levelOf(ctx: Context, t: Trip): Int {
        if (!t.completed) return -1
        val p = ctx.getSharedPreferences("cfg", Context.MODE_PRIVATE)
        val minKm = p.getFloat("minPerKm", 2.5f)
        val minHour = p.getFloat("minPerHour", 60f)
        val longPick = p.getFloat("longPickupKm", 4f)
        val minKmLong = p.getFloat("minPerKmLong", 3f)

        val totalKm = t.pk + t.tk
        val grossPerKm = if (totalKm > 0f) t.price / totalKm else 0f
        val grossPerHour = if (t.min > 0f) t.price / (t.min / 60f) else 0f

        val isLong = longPick > 0f && t.pk >= longPick
        val minEff = if (isLong) maxOf(minKm, minKmLong) else minKm
        val lvKm = when {
            grossPerKm >= minEff * 1.2f -> 2
            grossPerKm >= minEff -> 1
            else -> 0
        }
        val lvH = if (t.min <= 0f || minHour <= 0f) 2 else when {
            grossPerHour >= minHour * 1.2f -> 2
            grossPerHour >= minHour -> 1
            else -> 0
        }
        return minOf(lvKm, lvH)
    }

    fun levelCounts(ctx: Context, period: String): LevelCounts {
        val eff = effStart(ctx, period)
        val all = readAllCached(ctx).filter { it.ts >= eff && it.completed }
        var prof = 0; var med = 0; var unprof = 0
        for (t in all) {
            when (levelOf(ctx, t)) {
                2 -> prof++
                1 -> med++
                else -> unprof++
            }
        }
        return LevelCounts(prof, med, unprof)
    }

    fun todayLevels(ctx: Context): List<Int> {
        val eff = startOf("DAY")
        val all = readAllCached(ctx).filter { it.ts >= eff && it.completed }
        return all.map { levelOf(ctx, it) }
    }
}
''')

# ========== GOAL GAUGE (cu sărbătoare la 100%) ==========
w('app/src/main/java/ro/profitride/GoalGaugeView.kt', r'''
package ro.profitride
import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import android.util.AttributeSet
import android.view.View

class GoalGaugeView @JvmOverloads constructor(context: Context, attrs: AttributeSet? = null) : View(context, attrs) {
    var money: Float = 0f
    var moneyGoal: Float = 1f
    var minutes: Float = 0f
    var minutesGoal: Float = 1f

    private val outerTrack = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeCap = Paint.Cap.BUTT }
    private val outerArc = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeCap = Paint.Cap.ROUND; color = Calc.GREEN }
    private val outerGlow = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; color = Color.parseColor("#5500E676"); strokeWidth = 20f }
    private val innerTrack = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeCap = Paint.Cap.BUTT }
    private val innerArc = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeCap = Paint.Cap.ROUND; color = Calc.AMBER }
    private val tick = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE }
    private val txt = Paint(Paint.ANTI_ALIAS_FLAG).apply { textAlign = Paint.Align.CENTER }
    private val rect = RectF()

    fun setData(m: Float, mGoal: Float, min: Float, minGoal: Float) {
        money = m; moneyGoal = if (mGoal > 0f) mGoal else 1f
        minutes = min; minutesGoal = if (minGoal > 0f) minGoal else 1f
        invalidate()
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        try {
            val d = resources.displayMetrics.density
            val w = width.toFloat(); val h = height.toFloat()
            val cx = w / 2f; val cy = h / 2f
            val outerStroke = 14f * d
            val innerStroke = 8f * d
            val gap = 10f * d
            val outerR = minOf(w, h) / 2f - outerStroke / 2f - 4f * d
            val innerR = outerR - outerStroke / 2f - gap - innerStroke / 2f

            outerTrack.strokeWidth = outerStroke
            outerTrack.color = Color.parseColor("#1F00E676")
            rect.set(cx - outerR, cy - outerR, cx + outerR, cy + outerR)
            canvas.drawArc(rect, -90f, 360f, false, outerTrack)

            innerTrack.strokeWidth = innerStroke
            innerTrack.color = Color.parseColor("#22FFC107")
            rect.set(cx - innerR, cy - innerR, cx + innerR, cy + innerR)
            canvas.drawArc(rect, -90f, 360f, false, innerTrack)

            tick.strokeWidth = 1.5f * d
            tick.color = Color.parseColor("#55FFFFFF")
            val tickLen = 6f * d
            for (a in intArrayOf(-90, 0, 90, 180)) {
                val rad = Math.toRadians(a.toDouble())
                val sx = cx + (outerR + tickLen / 2) * Math.cos(rad).toFloat()
                val sy = cy + (outerR + tickLen / 2) * Math.sin(rad).toFloat()
                val ex = cx + (outerR - tickLen / 2) * Math.cos(rad).toFloat()
                val ey = cy + (outerR - tickLen / 2) * Math.sin(rad).toFloat()
                canvas.drawLine(sx, sy, ex, ey, tick)
            }

            val moneyFrac = (money / moneyGoal).coerceIn(0f, 1f)
            val celebrated = money >= moneyGoal && moneyGoal > 0f

            if (celebrated) {
                outerGlow.strokeWidth = (20f + 8f * (System.currentTimeMillis() % 2000) / 2000f) * d
                rect.set(cx - outerR, cy - outerR, cx + outerR, cy + outerR)
                canvas.drawArc(rect, -90f, 360f, false, outerGlow)
            }

            outerArc.strokeWidth = outerStroke
            outerArc.color = if (celebrated) Color.parseColor("#39FF9C") else Calc.GREEN
            rect.set(cx - outerR, cy - outerR, cx + outerR, cy + outerR)
            canvas.drawArc(rect, -90f, 360f * moneyFrac, false, outerArc)

            val timeFrac = (minutes / minutesGoal).coerceIn(0f, 1f)
            innerArc.strokeWidth = innerStroke
            rect.set(cx - innerR, cy - innerR, cx + innerR, cy + innerR)
            canvas.drawArc(rect, -90f, 360f * timeFrac, false, innerArc)

            txt.textSize = 10f * d
            txt.color = Color.parseColor("#7A8A7F")
            canvas.drawText(if (celebrated) "🎉 ȚINTĂ ATINSĂ!" else "ȚI-AU INTRAT AZI", cx, cy - 55f * d, txt)

            txt.textSize = 42f * d
            txt.color = if (celebrated) Color.parseColor("#39FF9C") else Calc.GREEN
            canvas.drawText("%.2f".format(money).replace('.', ','), cx, cy + 4f * d, txt)

            txt.textSize = 12f * d
            txt.color = Color.parseColor("#C8D2CC")
            canvas.drawText("din ținta de %.0f lei".format(moneyGoal), cx, cy + 30f * d, txt)

            val hh = (minutes / 60f).toInt()
            val mm = (minutes % 60f).toInt()
            val goalH = (minutesGoal / 60f).toInt()
            txt.textSize = 12f * d
            txt.color = Calc.AMBER
            canvas.drawText("%d h %02d min din %d ore".format(hh, mm, goalH), cx, cy + 55f * d, txt)
        } catch (_: Throwable) {}
    }
}
''')

# ========== MINI GAUGE (cu segmente trip + subtext) ==========
w('app/src/main/java/ro/profitride/MiniGaugeView.kt', r'''
package ro.profitride
import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import android.util.AttributeSet
import android.view.View

class MiniGaugeView @JvmOverloads constructor(context: Context, attrs: AttributeSet? = null) : View(context, attrs) {
    private var valueText = "-"
    private var labelText = ""
    private var subText = ""
    private var fraction = 0f
    private var arcColor = Calc.GREEN

    private var tripLevels: List<Int> = emptyList()
    private var isTripSegments = false

    private val track = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE; strokeCap = Paint.Cap.ROUND
        color = Color.parseColor("#1F00E676")
    }
    private val arc = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE; strokeCap = Paint.Cap.ROUND; color = Calc.GREEN
    }
    private val segPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE; strokeCap = Paint.Cap.BUTT
    }
    private val segTrack = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE; strokeCap = Paint.Cap.BUTT
        color = Color.parseColor("#1AFFFFFF")
    }
    private val txt = Paint(Paint.ANTI_ALIAS_FLAG).apply { textAlign = Paint.Align.CENTER }
    private val subPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { textAlign = Paint.Align.CENTER }
    private val rect = RectF()

    fun setData(value: String, label: String, frac: Float, color: Int = Calc.GREEN, sub: String = "") {
        valueText = value
        labelText = label
        subText = sub
        fraction = frac.coerceIn(0f, 1f)
        arcColor = color
        isTripSegments = false
        invalidate()
    }

    fun setTripSegments(levels: List<Int>, value: String, label: String, sub: String = "") {
        tripLevels = levels
        valueText = value
        labelText = label
        subText = sub
        isTripSegments = true
        invalidate()
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        try {
            val d = resources.displayMetrics.density
            val w = width.toFloat(); val h = height.toFloat()
            val cx = w / 2f; val cy = h / 2f
            val stroke = 7f * d
            val r = minOf(w, h) / 2f - stroke / 2f - 4f * d
            rect.set(cx - r, cy - r, cx + r, cy + r)

            if (isTripSegments) {
                segTrack.strokeWidth = stroke
                canvas.drawArc(rect, -90f, 360f, false, segTrack)

                val n = tripLevels.size
                if (n > 0) {
                    val slot = 360f / n
                    val gap = if (n == 1) 0f else Math.min(6f, slot * 0.25f)
                    val drawSweep = (slot - gap).coerceAtLeast(1f)
                    segPaint.strokeWidth = stroke
                    for (i in 0 until n) {
                        val level = tripLevels[i]
                        segPaint.color = when (level) {
                            2 -> Color.parseColor("#00E676")
                            1 -> Color.parseColor("#FFC107")
                            else -> Color.parseColor("#5A6A63")
                        }
                        val start = -90f + i * slot + gap / 2f
                        canvas.drawArc(rect, start, drawSweep, false, segPaint)
                    }
                }
            } else {
                track.strokeWidth = stroke
                canvas.drawArc(rect, -90f, 360f, false, track)

                arc.strokeWidth = stroke
                arc.color = arcColor
                canvas.drawArc(rect, -90f, 360f * fraction, false, arc)
            }

            txt.textSize = 22f * d
            txt.color = Color.parseColor("#F2F5F3")
            canvas.drawText(valueText, cx, cy + 4f * d, txt)

            txt.textSize = 11f * d
            txt.color = Color.parseColor("#7A8A7F")
            canvas.drawText(labelText, cx, cy + 22f * d, txt)

            if (subText.isNotEmpty()) {
                subPaint.textSize = 9f * d
                subPaint.color = Color.parseColor("#667066")
                canvas.drawText(subText, cx, cy + 38f * d, subPaint)
            }
        } catch (_: Throwable) {}
    }
}
''')

# ========== BAR CHART ==========
w('app/src/main/java/ro/profitride/BarChartView.kt', r'''
package ro.profitride
import android.content.Context
import android.content.res.Configuration
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.DashPathEffect
import android.graphics.Paint
import android.util.AttributeSet
import android.view.View

class BarChartView @JvmOverloads constructor(context: Context, attrs: AttributeSet? = null) : View(context, attrs) {
    private var values: FloatArray = FloatArray(0)
    private var labels: Array<String> = emptyArray()
    private var targetLine: Float? = null
    private var highlightIndex: Int = -1
    private var showPercent: Boolean = false

    private val barP = Paint(Paint.ANTI_ALIAS_FLAG)
    private val glowP = Paint(Paint.ANTI_ALIAS_FLAG)
    private val txtP = Paint(Paint.ANTI_ALIAS_FLAG).apply { textAlign = Paint.Align.CENTER }
    private val lineP = Paint().apply { strokeWidth = 1.5f }
    private val targetP = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE; strokeWidth = 2f; color = Color.parseColor("#AAAAAA")
    }

    fun setData(
        v: FloatArray,
        l: Array<String>,
        target: Float? = null,
        highlight: Int = -1,
        percent: Boolean = false
    ) {
        values = v
        labels = l
        targetLine = target
        highlightIndex = highlight
        showPercent = percent
        invalidate()
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        try {
            val n = values.size
            if (n == 0) return
            val d = resources.displayMetrics.density
            val w = width.toFloat(); val h = height.toFloat()
            val top = 18f * d; val bottom = h - 22f * d
            val maxV = maxOf(values.maxOrNull() ?: 0f, targetLine ?: 0f, 1f)
            val minV = minOf(values.minOrNull() ?: 0f, 0f)
            val range = maxOf(maxV - minV, 1f)
            val zeroY = bottom - (0f - minV) / range * (bottom - top)
            val slot = w / n
            val bw = slot * 0.62f
            val night = (resources.configuration.uiMode and Configuration.UI_MODE_NIGHT_MASK) == Configuration.UI_MODE_NIGHT_YES
            val fg = if (night) Color.parseColor("#7A8A7F") else Color.parseColor("#666666")
            txtP.color = fg; lineP.color = fg

            canvas.drawLine(0f, zeroY, w, zeroY, lineP)

            targetLine?.let { tgt ->
                if (tgt > 0f) {
                    val ty = bottom - (tgt - minV) / range * (bottom - top)
                    targetP.pathEffect = DashPathEffect(floatArrayOf(10f, 8f), 0f)
                    canvas.drawLine(0f, ty, w, ty, targetP)
                }
            }

            for (i in 0 until n) {
                val v = values[i]
                val cx = slot * i + slot / 2
                val y = bottom - (v - minV) / range * (bottom - top)
                val t = minOf(y, zeroY)
                val b = maxOf(maxOf(y, zeroY), t + 1f)

                if (i == highlightIndex && v > 0f) {
                    glowP.color = Color.parseColor("#5500E676")
                    canvas.drawRoundRect(cx - bw / 2 - 4 * d, t - 4 * d, cx + bw / 2 + 4 * d, b + 4 * d, 8f * d, 8f * d, glowP)
                    barP.color = Color.parseColor("#6BFFB0")
                } else {
                    barP.color = if (v >= 0f) Calc.GREEN else Calc.RED
                }
                canvas.drawRoundRect(cx - bw / 2, t, cx + bw / 2, b, 6f * d, 6f * d, barP)

                txtP.textSize = 10f * d
                val lb = labels.getOrNull(i) ?: ""
                if (lb.isNotEmpty()) canvas.drawText(lb, cx, h - 4f * d, txtP)

                if (n <= 24 && v > 0f) {
                    txtP.textSize = 10f * d
                    val tgt = targetLine
                    if (showPercent && tgt != null && tgt > 0f) {
                        val pct = (v / tgt * 100f).toInt()
                        txtP.color = when {
                            pct >= 100 -> Calc.GREEN
                            pct >= 80 -> Calc.AMBER
                            else -> Color.parseColor("#FF8A80")
                        }
                        canvas.drawText("${pct}%", cx, t - 4f * d, txtP)
                    } else {
                        txtP.color = if (i == highlightIndex) Calc.GREEN else fg
                        canvas.drawText("%.0f".format(v), cx, t - 4f * d, txtP)
                    }
                    txtP.color = fg
                }
            }
        } catch (_: Throwable) {}
    }
}
''')

# ========== CALENDAR GRID ==========
w('app/src/main/java/ro/profitride/CalendarGridView.kt', r'''
package ro.profitride
import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import android.util.AttributeSet
import android.view.View
import java.util.Calendar

class CalendarGridView @JvmOverloads constructor(context: Context, attrs: AttributeSet? = null) : View(context, attrs) {
    private var year = 0; private var month = 0
    private var dailyNet: Map<Int, Float> = emptyMap()
    private var goalDaily: Float = 1f
    private val txt = Paint(Paint.ANTI_ALIAS_FLAG).apply { textAlign = Paint.Align.CENTER }
    private val ringTrack = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeWidth = 3f; color = Color.parseColor("#1F00E676") }
    private val ring = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeCap = Paint.Cap.ROUND; color = Calc.GREEN }
    private val todayRing = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; color = Color.parseColor("#7A8A7F") }
    private val dot = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Calc.GREEN }
    private val rect = RectF()

    private val DAY_LABELS = arrayOf("Lu","Ma","Mi","Jo","Vi","Sâ","Du")

    fun setMonth(y: Int, m: Int, net: Map<Int, Float>, goal: Float) {
        year = y; month = m; dailyNet = net; goalDaily = if (goal > 0f) goal else 1f; invalidate()
    }

    override fun onMeasure(widthMeasureSpec: Int, heightMeasureSpec: Int) {
        val w = MeasureSpec.getSize(widthMeasureSpec)
        val cell = w / 7f
        val rows = 6 + 1
        setMeasuredDimension(w, (cell * rows + 8f).toInt())
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        try {
            if (year == 0) return
            val d = resources.displayMetrics.density
            val w = width.toFloat()
            val cell = w / 7f

            txt.textSize = 11f * d
            txt.color = Color.parseColor("#7A8A7F")
            for (i in 0..6) {
                canvas.drawText(DAY_LABELS[i], cell * i + cell / 2f, cell * 0.6f, txt)
            }

            val cal = Calendar.getInstance()
            cal.set(year, month, 1)
            var firstDow = cal.get(Calendar.DAY_OF_WEEK) - 2
            if (firstDow < 0) firstDow += 7
            val daysInMonth = cal.getActualMaximum(Calendar.DAY_OF_MONTH)
            val today = Calendar.getInstance()
            val isCurrentMonth = today.get(Calendar.YEAR) == year && today.get(Calendar.MONTH) == month
            val todayDay = today.get(Calendar.DAY_OF_MONTH)

            for (day in 1..daysInMonth) {
                val idx = firstDow + day - 1
                val col = idx % 7; val row = idx / 7
                val cx = cell * col + cell / 2f
                val cy = cell * (row + 1) + cell / 2f
                val r = cell * 0.32f

                val net = dailyNet[day] ?: 0f
                val worked = dailyNet.containsKey(day)
                val isToday = isCurrentMonth && day == todayDay

                if (worked && net > 0f) {
                    val frac = (net / goalDaily).coerceIn(0f, 1f)
                    ringTrack.strokeWidth = 3f * d
                    rect.set(cx - r, cy - r, cx + r, cy + r)
                    canvas.drawArc(rect, -90f, 360f, false, ringTrack)

                    ring.strokeWidth = 3f * d
                    canvas.drawArc(rect, -90f, 360f * frac, false, ring)
                } else if (isToday) {
                    todayRing.strokeWidth = 1.5f * d
                    rect.set(cx - r, cy - r, cx + r, cy + r)
                    canvas.drawArc(rect, -90f, 360f, false, todayRing)
                    canvas.drawCircle(cx, cy - r - 4f * d, 2f * d, dot)
                }

                txt.textSize = 13f * d
                txt.color = when {
                    isToday -> Color.parseColor("#F2F5F3")
                    worked -> Color.parseColor("#F2F5F3")
                    else -> Color.parseColor("#4A5952")
                }
                canvas.drawText(day.toString(), cx, cy + 5f * d, txt)
            }
        } catch (_: Throwable) {}
    }
}
''')# ========== MAIN ACTIVITY ==========
w('app/src/main/java/ro/profitride/MainActivity.kt', r'''
package ro.profitride
import android.Manifest
import android.app.AlertDialog
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.provider.Settings
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ProgressBar
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
import java.text.SimpleDateFormat
import java.util.Calendar
import java.util.Date
import java.util.Locale
import java.util.concurrent.TimeUnit

class MainActivity : AppCompatActivity() {
    private val handler = Handler(Looper.getMainLooper())
    private val ticker = object : Runnable {
        override fun run() {
            try {
                refreshGoal()
                refreshLastTrip()
            } catch (_: Exception) {}
            handler.postDelayed(this, 60_000L)
        }
    }

    private val lastTripRefresher = object : Runnable {
        override fun run() {
            try { refreshLastTrip() } catch (_: Exception) {}
            handler.postDelayed(this, 30_000L)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        try { initListeners() } catch (e: Throwable) { logD("listeners: ${e.message}") }
        handler.postDelayed({ try { requestNotifPermission() } catch (_: Throwable) {} }, 500L)
        handler.postDelayed({ Thread { try { initWorkManager() } catch (_: Throwable) {} }.start() }, 1500L)
    }

    private fun logD(msg: String) {
        try { openFileOutput("debug.txt", MODE_APPEND).bufferedWriter().use {
            it.appendLine("${System.currentTimeMillis()}: MAIN $msg") } } catch (_: Throwable) {}
    }

    private fun requestNotifPermission() {
        if (Build.VERSION.SDK_INT >= 33 &&
            ContextCompat.checkSelfPermission(this, Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            ActivityCompat.requestPermissions(this, arrayOf(Manifest.permission.POST_NOTIFICATIONS), 101)
        }
    }

    private fun initWorkManager() {
        try {
            val wr = PeriodicWorkRequestBuilder<ExpiryWorker>(1, TimeUnit.DAYS).build()
            WorkManager.getInstance(this).enqueueUniquePeriodicWork("ExpiryCheck", ExistingPeriodicWorkPolicy.KEEP, wr)
        } catch (_: Throwable) {}
    }

    private fun ensureSessionStart() {
        val p = getSharedPreferences("cfg", MODE_PRIVATE)
        val today = Trips.startOf("DAY")
        val saved = p.getLong("session_start_ts", 0L)
        if (saved < today) p.edit().putLong("session_start_ts", System.currentTimeMillis()).apply()
    }

    private fun sessionStart(): Long {
        val p = getSharedPreferences("cfg", MODE_PRIVATE)
        val today = Trips.startOf("DAY")
        val saved = p.getLong("session_start_ts", 0L).takeIf { it >= today }
        val firstOffer = Trips.readAll(this).first
            .filter { it.ts >= today && !it.dead }
            .map { it.offerTs.takeIf { t -> t > 0 } ?: it.ts }
            .minOrNull()
        return listOfNotNull(saved, firstOffer).minOrNull() ?: System.currentTimeMillis()
    }

    private fun initListeners() {
        findViewById<Button>(R.id.btnCalc)?.setOnClickListener { open(SummaryActivity::class.java) }
        findViewById<Button>(R.id.btnAccessibility)?.setOnClickListener {
            try {
                if (!Settings.canDrawOverlays(this)) Toast.makeText(this, "Acordă întâi overlay", Toast.LENGTH_LONG).show()
                startActivity(Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS))
            } catch (_: Exception) {}
        }
        findViewById<Button>(R.id.btnOverlay)?.setOnClickListener {
            try { startActivity(Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, Uri.parse("package:$packageName"))) } catch (_: Exception) {}
        }
        findViewById<Button>(R.id.btnDebug)?.setOnClickListener {
            try {
                val d = try { openFileInput("debug.txt").bufferedReader().use { it.readText() } } catch (e: Exception) { "Nu există log." }
                AlertDialog.Builder(this).setTitle("Log debug").setMessage(d.takeLast(5000)).setPositiveButton("OK", null).show()
            } catch (_: Exception) {}
        }
        findViewById<TextView>(R.id.btnMenu)?.setOnClickListener { open(SettingsActivity::class.java) }
        findViewById<LinearLayout>(R.id.btnVehicle)?.setOnClickListener { open(VehicleActivity::class.java) }
        findViewById<Button>(R.id.btnStop)?.setOnClickListener {
            AlertDialog.Builder(this).setTitle("Oprești urmărirea?")
                .setMessage("Bara laterală și citirea ofertelor se opresc complet. Poți reporni deschizând aplicația.")
                .setPositiveButton("Da") { _, _ ->
                    OfferReader.isStopped = true
                    Toast.makeText(this, "Urmărire oprită", Toast.LENGTH_SHORT).show()
                }
                .setNegativeButton("Nu", null).show()
        }
        findViewById<TextView>(R.id.tvLastLabel)?.setOnClickListener { open(TripsActivity::class.java) }
        findViewById<TextView>(R.id.tvLastPlatform)?.setOnClickListener { open(TripsActivity::class.java) }
        findViewById<TextView>(R.id.tvLastPrice)?.setOnClickListener { open(TripsActivity::class.java) }
        findViewById<MiniGaugeView>(R.id.miniTrips)?.setOnClickListener { open(TripsActivity::class.java) }
        findViewById<MiniGaugeView>(R.id.miniPerHour)?.setOnClickListener { open(HoursActivity::class.java) }
        findViewById<MiniGaugeView>(R.id.miniCash)?.setOnClickListener { open(CashActivity::class.java) }
        findViewById<MiniGaugeView>(R.id.miniKm)?.setOnClickListener { open(TripsActivity::class.java) }
    }

    private fun open(c: Class<*>) {
        try {
            val i = Intent(this, c)
            if (c == TripsActivity::class.java || c == SummaryActivity::class.java) i.putExtra("PERIOADA", "DAY")
            startActivity(i)
        } catch (_: Exception) {}
    }

    override fun onResume() {
        super.onResume()
        try {
            if (OfferReader.isStopped) OfferReader.isStopped = false
        } catch (_: Exception) {}

        try {
            val fixed = Trips.cleanupStaleInProgress(this)
            if (fixed > 0) logD("cleanup stale in-progress: $fixed")
        } catch (_: Exception) {}

        ensureSessionStart()
        refreshGoal()
        refreshLastTrip()
        refreshVehicleSub()
        handler.removeCallbacks(ticker)
        handler.postDelayed(ticker, 60_000L)
        handler.removeCallbacks(lastTripRefresher)
        handler.postDelayed(lastTripRefresher, 30_000L)
    }

    override fun onPause() {
        handler.removeCallbacks(ticker)
        handler.removeCallbacks(lastTripRefresher)
        super.onPause()
    }

    private fun refreshGoal() {
        try {
            val p = getSharedPreferences("cfg", MODE_PRIVATE)
            val goal = p.getFloat("goalDaily", 500f)
            val goalHours = p.getFloat("goalHours", 8f)
            val st = Trips.stats(this, "DAY")
            val start = sessionStart()
            val now = System.currentTimeMillis()
            val elapsedMin = ((now - start) / 60000f).coerceAtLeast(0f)

            findViewById<GoalGaugeView>(R.id.goalGauge)?.setData(
                st.netAfterFixed, goal, elapsedMin, goalHours * 60f
            )

            val remaining = (goal - st.netAfterFixed).coerceAtLeast(0f)
            val rate = if (elapsedMin > 0f) st.netAfterFixed / elapsedMin else 0f
            val timeNeeded = if (rate > 0f) remaining / rate else 0f
            val hh = (timeNeeded / 60f).toInt()
            val mm = (timeNeeded % 60f).toInt()

            findViewById<TextView>(R.id.tvGaugeInfo)?.text = when {
                goal <= 0f -> "Setează un obiectiv din Setări"
                remaining <= 0f -> "🎉 Ținta atinsă! +%.2f lei peste".format(st.netAfterFixed - goal).replace('.', ',')
                rate > 0f -> "Până la ținta: %.2f lei · cam %d h %02d min în ritmul acesta".format(remaining, hh, mm).replace('.', ',')
                else -> "Ținta: %.0f lei".format(goal)
            }

            val cal = Calendar.getInstance().apply { timeInMillis = start }
            val dayFmt = SimpleDateFormat("EEE, d MMM", Locale("ro", "RO"))
            findViewById<TextView>(R.id.tvSessionPill)?.text =
                "La drum din %02d:%02d  ·  %s".format(
                    cal.get(Calendar.HOUR_OF_DAY), cal.get(Calendar.MINUTE),
                    dayFmt.format(cal.time).replaceFirstChar { it.uppercase() }
                )

            val targetRate = if (goalHours > 0f) goal / goalHours else 0f
            val rateNow = if (elapsedMin > 0f) st.netAfterFixed / (elapsedMin / 60f) else 0f
            val rateFrac = if (targetRate > 0f) (rateNow / targetRate).coerceIn(0f, 1f) else 0f
            val cashFrac = if (st.cashGross > 0f) (st.cashGross / maxOf(st.cashGross, st.rev)).coerceIn(0f, 1f) else 0f
            val rateDelta = if (targetRate > 0f) ((rateNow / targetRate - 1f) * 100f).toInt() else 0

            val levels = Trips.todayLevels(this)
            val profCount = levels.count { it == 2 }
            val profPct = if (levels.isNotEmpty()) (profCount * 100 / levels.size) else 0
            findViewById<MiniGaugeView>(R.id.miniTrips)?.setTripSegments(
                levels,
                levels.size.toString(),
                "curse ›",
                if (levels.isNotEmpty()) "$profPct% profitabile" else ""
            )

            findViewById<MiniGaugeView>(R.id.miniPerHour)?.setData(
                "%.0f".format(rateNow),
                "lei/oră ›",
                rateFrac,
                Calc.GREEN,
                if (targetRate > 0f) "${if (rateDelta >= 0) "+" else ""}$rateDelta% față de țintă" else ""
            )

            val cashPctTotal = if (st.rev > 0f) (st.cashGross / st.rev * 100f).toInt() else 0
            findViewById<MiniGaugeView>(R.id.miniCash)?.setData(
                "%.0f".format(st.cashGross),
                "lei cash ›",
                cashFrac,
                Calc.GREEN,
                if (st.rev > 0f) "$cashPctTotal% din total" else ""
            )

            // Mini gauge km (albastru)
            val tripsToday = Trips.readAll(this).first.filter { it.ts >= Trips.startOf("DAY") && !it.dead }
            val totalKm = tripsToday.sumOf { (it.pk + it.tk).toDouble() }.toFloat()
            val kmClient = tripsToday.sumOf { it.tk.toDouble() }.toFloat()
            val kmPickup = tripsToday.sumOf { it.pk.toDouble() }.toFloat()
            val kmFrac = (totalKm / 100f).coerceIn(0f, 1f)
            findViewById<MiniGaugeView>(R.id.miniKm)?.setData(
                "%.0f".format(totalKm),
                "km ›",
                kmFrac,
                Calc.BLUE,
                if (totalKm > 0f) "%.0f cu client".format(kmClient) else "0 km"
            )
        } catch (_: Exception) {}
    }

    private fun refreshLastTrip() {
        try {
            val t = Trips.lastTripToday(this)
            val card = findViewById<android.view.View>(R.id.lastTripCard)
            if (t == null) { card?.visibility = android.view.View.GONE; return }
            card?.visibility = android.view.View.VISIBLE

            val dfTime = SimpleDateFormat("HH:mm", Locale.getDefault())
            val dfDay = SimpleDateFormat("d MMM", Locale("ro", "RO"))
            val whenTxt = if (Trips.dayKey(t.ts) == Trips.dayKey(System.currentTimeMillis())) {
                dfTime.format(Date(t.offerTs.takeIf { it > 0 } ?: t.ts))
            } else dfDay.format(Date(t.ts))

            findViewById<TextView>(R.id.tvLastLabel)?.text = "ULTIMA CURSĂ  ·  $whenTxt"
            findViewById<TextView>(R.id.tvLastPlatform)?.text = "${t.platform} · ${t.paymentType}"

            if (t.inProgress) {
                findViewById<TextView>(R.id.tvLastPrice)?.text = "în curs…"
                findViewById<TextView>(R.id.tvLastRemain)?.text = ""
                findViewById<TextView>(R.id.tvLastDetails)?.text =
                    "Ofertă %.2f lei".format(t.offerPrice.takeIf { it > 0 } ?: t.price).replace('.', ',')
                return
            }

            findViewById<TextView>(R.id.tvLastPrice)?.text = "%.2f lei".format(t.price).replace('.', ',')
            val remain = (t.price - t.fuel).coerceAtLeast(0f)
            findViewById<TextView>(R.id.tvLastRemain)?.text =
                "îți rămân %.2f lei după combustibil".format(remain).replace('.', ',')

            val perKm = if (t.totalKm > 0f) t.price / t.totalKm else 0f
            val perHour = if (t.min > 0f) t.price / (t.min / 60f) else 0f
            val parts = ArrayList<String>()
            parts.add("%.0f km".format(t.totalKm).replace('.', ','))
            if (t.min > 0f) parts.add("%.0f min".format(t.min))
            parts.add("%.2f lei/km".format(perKm).replace('.', ','))
            if (perHour > 0f) parts.add("%.0f lei/oră".format(perHour))
            findViewById<TextView>(R.id.tvLastDetails)?.text = parts.joinToString("  ·  ")
        } catch (_: Exception) {}
    }

    private fun refreshVehicleSub() {
        try {
            val p = getSharedPreferences("vehicle", MODE_PRIVATE)
            val now = System.currentTimeMillis()
            val items = listOf(
                "rca" to "RCA", "rcaPers" to "RCA Pers.", "rcaBag" to "RCA Bag.",
                "itp" to "ITP", "stingator" to "Stingător", "trusa" to "Trusă",
                "copie" to "Copie", "ecusoane" to "Ecusoane", "fisa" to "Fișă med."
            )
            var soonestDays = Int.MAX_VALUE
            var soonestName = ""
            var expiredCount = 0
            for ((k, n) in items) {
                val e = p.getLong(k, 0L)
                if (e <= 0) continue
                val days = ((e - now) / 86_400_000L).toInt()
                if (days < 0) {
                    expiredCount++
                    if (-days < soonestDays) { soonestDays = -days; soonestName = n }
                } else if (days < 30) {
                    if (days < soonestDays) { soonestDays = days; soonestName = n }
                }
            }
            val sub = findViewById<TextView>(R.id.tvVehicleSub)
            sub?.text = when {
                expiredCount > 0 && soonestDays != Int.MAX_VALUE ->
                    "⚠ $soonestName expirat acum ${soonestDays}z"
                expiredCount > 0 -> "⚠ $expiredCount document(e) expirate"
                soonestDays == Int.MAX_VALUE -> "Toate documentele sunt valide"
                else -> "⚠ $soonestName expiră în $soonestDays zile"
            }
        } catch (_: Exception) {}
    }
}
''')

# ========== TRIPS ACTIVITY ==========
w('app/src/main/java/ro/profitride/TripsActivity.kt', r'''
package ro.profitride
import android.content.Context
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.view.ViewGroup
import android.widget.BaseAdapter
import android.widget.LinearLayout
import android.widget.ListView
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import java.text.SimpleDateFormat
import java.util.Calendar
import java.util.Date
import java.util.Locale

class TripsActivity : AppCompatActivity() {
    private var period: String = "DAY"
    private var filter: String = "all"
    private lateinit var listView: ListView

    sealed class Row {
        data class Summary(val label: String, val amount: Float, val subtext: String) : Row()
        data class Group(val title: String, val count: Int, val total: Float, val items: List<Trips.Trip>, val expanded: Boolean) : Row()
        data class TripItem(val trip: Trips.Trip, val isBest: Boolean, val level: Int) : Row()
        data class More(val text: String, val groupKey: String) : Row()
    }

    private val expandedGroups = HashMap<String, Boolean>()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        try {
            setContentView(R.layout.activity_trips)
            period = intent.getStringExtra("PERIOADA") ?: "DAY"
            filter = intent.getStringExtra("FILTER") ?: "all"
            listView = findViewById(R.id.lvTrips)
            findViewById<TextView>(R.id.btnBack)?.setOnClickListener { finish() }
            findViewById<TextView>(R.id.btnInfo)?.setOnClickListener {
                android.app.AlertDialog.Builder(this).setTitle("Cursele")
                    .setMessage("Atinge o cursă ca s-o vezi. Grupele se deschid pe segmente orare.\n\nSimboluri:\n★ cea mai bună cursă\n● verde = rentabil\n● galben = mediu\n● gri = nerentabil\n— nu s-a făcut\n• în curs").setPositiveButton("OK", null).show()
            }
            refresh()
        } catch (e: Exception) { finish() }
    }

    override fun onResume() { super.onResume(); try { refresh() } catch (_: Exception) {} }

    private fun dfHeader(period: String): String {
        val now = Date()
        val ro = Locale("ro", "RO")
        return when (period) {
            "DAY" -> SimpleDateFormat("EEEE, d MMM", ro).format(now).replaceFirstChar { it.uppercase() }
            "WEEK" -> "Săptămâna aceasta"
            "MONTH" -> SimpleDateFormat("MMMM yyyy", ro).format(now).replaceFirstChar { it.uppercase() }
            else -> SimpleDateFormat("yyyy", ro).format(now)
        }
    }

    private fun segmentFor(ts: Long): String {
        val h = Calendar.getInstance().apply { timeInMillis = ts }.get(Calendar.HOUR_OF_DAY)
        return when {
            h in 4..6 -> "Devreme 04–07"
            h in 7..10 -> "Dimineața 07–11"
            h in 11..13 -> "La prânz 11–14"
            h in 14..17 -> "După-amiaza 14–18"
            h in 18..21 -> "Seara 18–22"
            else -> "Noaptea 22–04"
        }
    }

    private fun refresh() {
        val eff = Trips.effStart(this, period)
        var items = Trips.readAll(this).first.filter { it.ts >= eff }
        if (filter == "cash") items = items.filter { it.cash }
        else if (filter == "card") items = items.filter { !it.cash }
        items = items.sortedByDescending { it.ts }

        findViewById<TextView>(R.id.tvTripsTitle)?.text = "Cursele"
        findViewById<TextView>(R.id.tvTripsDate)?.text = dfHeader(period)

        val st = Trips.stats(this, period)
        val rows = ArrayList<Row>()

        val totalNet = items.filter { it.completed }.sumOf { it.price.toDouble() }.toFloat()
        val cashGross = items.filter { it.cash && it.completed }.sumOf { (it.price + it.com).toDouble() }.toFloat()
        val subLine = buildString {
            val rateH = if (st.min > 0f) st.netAfterFixed / (st.min / 60f) else 0f
            if (rateH > 0f) append("%.0f lei/oră".format(rateH)).append("  ·  ")
            if (cashGross > 0f) append("cash %.0f".format(cashGross)).append(" · se ia din contul aplicației")
        }.trimEnd(' ', '·', ' ')
        rows.add(Row.Summary("AZI", totalNet, subLine))

        val best = items.filter { it.completed && it.price > 0f }.maxByOrNull { it.price }

        if (items.isEmpty()) {
            android.widget.Toast.makeText(this, "Nicio cursă în această perioadă", android.widget.Toast.LENGTH_SHORT).show()
        } else {
            val groups = if (period == "DAY") items.groupBy { segmentFor(it.ts) }
            else {
                val dfDay = SimpleDateFormat("EEEE d MMM", Locale("ro", "RO"))
                items.groupBy { dfDay.format(Date(it.ts)).replaceFirstChar { c -> c.uppercase() } }
            }
            val order = if (period == "DAY")
                listOf("Noaptea 22–04", "Seara 18–22", "După-amiaza 14–18", "La prânz 11–14", "Dimineața 07–11", "Devreme 04–07")
            else groups.keys.sortedByDescending { k -> groups[k]!!.maxOf { it.ts } }

            for (key in order) {
                val g = groups[key] ?: continue
                if (g.isEmpty()) continue
                val completedCount = g.count { it.completed }
                val total = g.filter { it.completed }.sumOf { it.price.toDouble() }.toFloat()
                val defaultExpanded = period != "DAY" || key == "La prânz 11–14" || key == "Dimineața 07–11" || key == "Devreme 04–07"
                val expanded = expandedGroups[key] ?: defaultExpanded
                rows.add(Row.Group(key, completedCount, total, g, expanded))

                if (expanded) {
                    val sorted = g.sortedByDescending { it.ts }
                    val visible = sorted.take(3)
                    for (t in visible) {
                        rows.add(Row.TripItem(
                            t,
                            best?.ts == t.ts && t.completed && t.price > 0f,
                            Trips.levelOf(this, t)
                        ))
                    }
                    if (sorted.size > 3) rows.add(Row.More("Încă ${sorted.size - 3} ${if (sorted.size - 3 == 1) "cursă" else "curse"}", key))
                }
            }
        }

        listView.adapter = TripsAdapter(this, rows)
        listView.setOnItemClickListener { _, _, position, _ ->
            when (val r = rows[position]) {
                is Row.Group -> { expandedGroups[r.title] = !r.expanded; refresh() }
                is Row.TripItem -> startActivity(Intent(this, TripDetailActivity::class.java).putExtra("LINE", r.trip.line))
                is Row.More -> { expandedGroups[r.groupKey] = !(expandedGroups[r.groupKey] ?: true); refresh() }
                else -> {}
            }
        }
    }

    private inner class TripsAdapter(val ctx: Context, val rows: List<Row>) : BaseAdapter() {
        override fun getCount() = rows.size
        override fun getItem(position: Int) = rows[position]
        override fun getItemId(position: Int) = position.toLong()
        override fun getItemViewType(position: Int) = when (rows[position]) {
            is Row.Summary -> 0; is Row.Group -> 1; is Row.TripItem -> 2; is Row.More -> 3
        }
        override fun getViewTypeCount() = 4
        override fun isEnabled(position: Int) = rows[position] !is Row.Summary

        override fun getView(position: Int, convertView: View?, parent: ViewGroup?): View {
            val d = resources.displayMetrics.density
            return when (val r = rows[position]) {
                is Row.Summary -> buildSummary(r, d)
                is Row.Group -> buildGroupHeader(r, d)
                is Row.TripItem -> buildTripRow(r, d)
                is Row.More -> buildMoreRow(r, d)
            }
        }

        private fun buildSummary(r: Row.Summary, d: Float): View {
            val ll = LinearLayout(ctx).apply {
                orientation = LinearLayout.VERTICAL
                background = resources.getDrawable(R.drawable.card_bg, theme)
                setPadding((14 * d).toInt(), (14 * d).toInt(), (14 * d).toInt(), (14 * d).toInt())
                layoutParams = LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT)
            }
            val top = LinearLayout(ctx).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
            }
            top.addView(TextView(ctx).apply {
                text = r.label
                setTextColor(Color.parseColor("#7A8A7F"))
                textSize = 13f
                layoutParams = LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f)
            })
            top.addView(TextView(ctx).apply {
                text = "%.2f lei".format(r.amount).replace('.', ',')
                setTextColor(Color.parseColor("#00E676"))
                textSize = 22f
                typeface = Typeface.DEFAULT_BOLD
            })
            ll.addView(top)
            if (r.subtext.isNotEmpty()) {
                ll.addView(TextView(ctx).apply {
                    text = r.subtext
                    setTextColor(Color.parseColor("#7A8A7F"))
                    textSize = 11f
                    setPadding(0, (4 * d).toInt(), 0, 0)
                })
            }
            return ll
        }

        private fun buildGroupHeader(r: Row.Group, d: Float): View {
            val ll = LinearLayout(ctx).apply {
                orientation = LinearLayout.VERTICAL
                background = resources.getDrawable(R.drawable.card_bg, theme)
                layoutParams = LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT)
            }
            val header = LinearLayout(ctx).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                setBackgroundColor(Color.parseColor("#2200E676"))
                setPadding((14 * d).toInt(), (12 * d).toInt(), (14 * d).toInt(), (12 * d).toInt())
            }
            header.addView(TextView(ctx).apply {
                text = r.title
                setTextColor(Color.parseColor("#F2F5F3"))
                textSize = 15f
                typeface = Typeface.DEFAULT_BOLD
                layoutParams = LinearLayout.LayoutParams(LinearLayout.LayoutParams.WRAP_CONTENT, LinearLayout.LayoutParams.WRAP_CONTENT).apply { marginEnd = (10 * d).toInt() }
            })
            header.addView(TextView(ctx).apply {
                text = "${r.count} ${if (r.count == 1) "cursă" else "curse"}"
                setTextColor(Color.parseColor("#7A8A7F"))
                textSize = 12f
                layoutParams = LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f)
            })
            header.addView(TextView(ctx).apply {
                text = "%.2f lei".format(r.total).replace('.', ',')
                setTextColor(Color.parseColor("#F2F5F3"))
                textSize = 15f
                typeface = Typeface.DEFAULT_BOLD
            })
            header.addView(TextView(ctx).apply {
                text = if (r.expanded) "  ▲" else "  ▼"
                setTextColor(Color.parseColor("#7A8A7F"))
                textSize = 12f
            })
            ll.addView(header)
            return ll
        }

        private fun buildTripRow(r: Row.TripItem, d: Float): View {
            val t = r.trip
            val ll = LinearLayout(ctx).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                background = resources.getDrawable(R.drawable.card_bg, theme)
                setPadding((14 * d).toInt(), (10 * d).toInt(), (14 * d).toInt(), (10 * d).toInt())
            }
            val left = LinearLayout(ctx).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                layoutParams = LinearLayout.LayoutParams(LinearLayout.LayoutParams.WRAP_CONTENT, LinearLayout.LayoutParams.WRAP_CONTENT)
            }
            val dotColor = when {
                t.dead -> Color.parseColor("#5A6A63")
                t.inProgress -> Color.parseColor("#7A8A7F")
                r.level == 2 -> Color.parseColor("#00E676")
                r.level == 1 -> Color.parseColor("#FFC107")
                else -> Color.parseColor("#5A6A63")
            }
            val dot = View(ctx).apply {
                background = GradientDrawable().apply {
                    shape = GradientDrawable.OVAL
                    setColor(dotColor)
                }
                layoutParams = LinearLayout.LayoutParams((10 * d).toInt(), (10 * d).toInt()).apply { marginEnd = (8 * d).toInt() }
            }
            left.addView(dot)
            val df = SimpleDateFormat("HH:mm", Locale.getDefault())
            left.addView(TextView(ctx).apply {
                text = df.format(Date(t.ts))
                setTextColor(Color.parseColor("#F2F5F3"))
                textSize = 14f
                typeface = Typeface.DEFAULT_BOLD
                layoutParams = LinearLayout.LayoutParams((48 * d).toInt(), LinearLayout.LayoutParams.WRAP_CONTENT)
            })
            ll.addView(left)

            val mid = LinearLayout(ctx).apply {
                orientation = LinearLayout.VERTICAL
                layoutParams = LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f)
            }
            val chipRow = LinearLayout(ctx).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
            }
            if (t.isPriority) chipRow.addView(makeChip("Priority", d))
            val payLabel = when {
                t.cash -> "cash"
                t.paymentType == Trips.PAY_CARD -> "card"
                else -> "?"
            }
            chipRow.addView(makeChip(payLabel, d))
            val kmTxt = if (t.totalKm > 0f) "%.1f km".format(t.totalKm).replace('.', ',') else ""
            chipRow.addView(TextView(ctx).apply {
                text = kmTxt
                setTextColor(Color.parseColor("#7A8A7F"))
                textSize = 11f
                setPadding((6 * d).toInt(), 0, 0, 0)
            })
            mid.addView(chipRow)
            val routeTxt = when {
                t.routeFrom.isNotEmpty() && t.routeTo.isNotEmpty() -> "${t.routeFrom} → ${t.routeTo}"
                t.routeFrom.isNotEmpty() -> "din ${t.routeFrom}"
                t.routeTo.isNotEmpty() -> "spre ${t.routeTo}"
                else -> ""
            }
            if (routeTxt.isNotEmpty()) {
                mid.addView(TextView(ctx).apply {
                    text = routeTxt
                    setTextColor(Color.parseColor("#F2F5F3"))
                    textSize = 13f
                    setPadding(0, (2 * d).toInt(), 0, 0)
                    maxLines = 1
                    ellipsize = android.text.TextUtils.TruncateAt.END
                })
            }
            ll.addView(mid)

            val right = LinearLayout(ctx).apply {
                orientation = LinearLayout.VERTICAL
                gravity = Gravity.END
                layoutParams = LinearLayout.LayoutParams(LinearLayout.LayoutParams.WRAP_CONTENT, LinearLayout.LayoutParams.WRAP_CONTENT)
            }
            when {
                t.dead -> {
                    right.addView(TextView(ctx).apply {
                        text = "—"
                        setTextColor(Color.parseColor("#7A8A7F"))
                        textSize = 16f
                        gravity = Gravity.END
                    })
                    right.addView(TextView(ctx).apply {
                        text = "nu s-a făcut"
                        setTextColor(Color.parseColor("#7A8A7F"))
                        textSize = 10f
                        gravity = Gravity.END
                    })
                }
                t.inProgress -> {
                    right.addView(TextView(ctx).apply {
                        text = "%.2f".format(t.price).replace('.', ',')
                        setTextColor(Color.parseColor("#F2F5F3"))
                        textSize = 16f
                        typeface = Typeface.DEFAULT_BOLD
                        gravity = Gravity.END
                    })
                    right.addView(TextView(ctx).apply {
                        text = "în curs"
                        setTextColor(Color.parseColor("#7A8A7F"))
                        textSize = 10f
                        gravity = Gravity.END
                    })
                }
                else -> {
                    val priceRow = LinearLayout(ctx).apply {
                        orientation = LinearLayout.HORIZONTAL
                        gravity = Gravity.CENTER_VERTICAL
                    }
                    priceRow.addView(TextView(ctx).apply {
                        text = "%.2f".format(t.price).replace('.', ',')
                        setTextColor(Color.parseColor("#F2F5F3"))
                        textSize = 17f
                        typeface = Typeface.DEFAULT_BOLD
                    })
                    if (r.isBest) {
                        priceRow.addView(TextView(ctx).apply {
                            text = " ★"
                            setTextColor(Color.parseColor("#00E676"))
                            textSize = 15f
                        })
                    }
                    right.addView(priceRow)
                    if (t.totalKm > 0f) {
                        val perKm = t.price / t.totalKm
                        val col = when (r.level) {
                            2 -> Color.parseColor("#00E676")
                            1 -> Color.parseColor("#FFC107")
                            else -> Color.parseColor("#5A6A63")
                        }
                        right.addView(TextView(ctx).apply {
                            text = "%.2f lei/km".format(perKm).replace('.', ',')
                            setTextColor(col)
                            textSize = 11f
                            gravity = Gravity.END
                        })
                    }
                }
            }
            ll.addView(right)
            return ll
        }

        private fun makeChip(text: String, d: Float): TextView {
            return TextView(ctx).apply {
                this.text = text
                setTextColor(Color.parseColor("#C8D2CC"))
                textSize = 10f
                setPadding((7 * d).toInt(), (2 * d).toInt(), (7 * d).toInt(), (2 * d).toInt())
                background = GradientDrawable().apply {
                    setColor(Color.parseColor("#33FFFFFF"))
                    cornerRadius = 10f * d
                }
                layoutParams = LinearLayout.LayoutParams(LinearLayout.LayoutParams.WRAP_CONTENT, LinearLayout.LayoutParams.WRAP_CONTENT).apply {
                    marginEnd = (6 * d).toInt()
                }
            }
        }

        private fun buildMoreRow(r: Row.More, d: Float): View {
            return LinearLayout(ctx).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                background = resources.getDrawable(R.drawable.card_bg, theme)
                setPadding((14 * d).toInt(), (10 * d).toInt(), (14 * d).toInt(), (10 * d).toInt())
                addView(TextView(ctx).apply {
                    text = r.text
                    setTextColor(Color.parseColor("#7A8A7F"))
                    textSize = 13f
                    layoutParams = LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f)
                })
                addView(TextView(ctx).apply {
                    text = "›"
                    setTextColor(Color.parseColor("#7A8A7F"))
                    textSize = 16f
                })
            }
        }
    }
}
''')

# ========== TRIP DETAIL ACTIVITY ==========
w('app/src/main/java/ro/profitride/TripDetailActivity.kt', r'''
package ro.profitride
import android.app.AlertDialog
import android.graphics.Color
import android.os.Bundle
import android.text.InputType
import android.view.View
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class TripDetailActivity : AppCompatActivity() {
    private val dfTime = SimpleDateFormat("HH:mm", Locale.getDefault())
    private val dfDate = SimpleDateFormat("EEEE, d MMM", Locale("ro", "RO"))
    private var line: Int = -1
    private var trip: Trips.Trip? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        try {
            setContentView(R.layout.activity_trip_detail)
            line = intent.getIntExtra("LINE", -1)
            findViewById<TextView>(R.id.btnBack)?.setOnClickListener { finish() }
            load()
        } catch (e: Exception) { finish() }
    }

    override fun onResume() { super.onResume(); try { load() } catch (_: Exception) {} }

    private fun load() {
        val t = Trips.readAll(this).first.find { it.line == line }
        if (t == null) { finish(); return }
        trip = t
        bind(t)
    }

    private fun bind(t: Trips.Trip) {
        val whenTxt = if (Trips.dayKey(t.ts) == Trips.dayKey(System.currentTimeMillis()))
            dfTime.format(Date(t.offerTs.takeIf { it > 0 } ?: t.ts))
        else dfTime.format(Date(t.ts))
        findViewById<TextView>(R.id.tvDetailTitle)?.text = "Cursa de la $whenTxt"
        findViewById<TextView>(R.id.tvDetailDate)?.text = dfDate.format(Date(t.ts)).replaceFirstChar { it.uppercase() }

        val badge = findViewById<TextView>(R.id.tvDetailBadge)
        badge?.text = t.platform
        badge?.setBackgroundResource(if (t.platform.equals("UBER", true)) R.drawable.badge_uber else R.drawable.chip_green)

        val payLabel = when (t.paymentType.lowercase()) {
            "cash" -> "cash"
            "card" -> "card"
            else -> "plată necunoscută"
        }
        findViewById<TextView>(R.id.tvDetailPlatform)?.text = "${t.platform} · $payLabel"

        findViewById<TextView>(R.id.tvDetailPrice)?.text = "%.2f".format(t.price).replace('.', ',')

        val route = when {
            t.routeFrom.isNotEmpty() && t.routeTo.isNotEmpty() -> "${t.routeFrom} → ${t.routeTo}"
            t.routeFrom.isNotEmpty() -> "din ${t.routeFrom}"
            t.routeTo.isNotEmpty() -> "spre ${t.routeTo}"
            else -> "Cursă"
        }
        findViewById<TextView>(R.id.tvDetailRoute)?.text = route

        val confirm = findViewById<TextView>(R.id.tvDetailConfirm)
        when {
            t.uncertain -> confirm?.text = "sumă din ofertă"
            t.inProgress -> confirm?.text = "în curs"
            t.dead -> confirm?.text = "nu s-a făcut"
            else -> confirm?.text = "sumă confirmată ✓"
        }
        confirm?.setTextColor(when {
            t.uncertain -> Color.parseColor("#7A8A7F")
            t.inProgress -> Color.parseColor("#7A8A7F")
            t.dead -> Color.parseColor("#FF5252")
            else -> Color.parseColor("#00E676")
        })

        val parts = ArrayList<String>()
        if (t.pk > 0f) parts.add("%.1f km până la client".format(t.pk).replace('.', ','))
        if (t.tk > 0f) parts.add("%.1f km cu client".format(t.tk).replace('.', ','))
        if (t.min > 0f) parts.add("%.0f min".format(t.min))
        findViewById<TextView>(R.id.tvDetailKm)?.text = parts.joinToString("  ·  ")
        findViewById<TextView>(R.id.tvDetailArea)?.text = "cartiere aproximative"

        val ronKmChip = findViewById<TextView>(R.id.tvDetailRonKm)
        val ronHChip = findViewById<TextView>(R.id.tvDetailRonH)
        val level = Trips.levelOf(this, t)
        if (t.totalKm > 0f) {
            val perKm = t.price / t.totalKm
            ronKmChip?.text = "%.2f lei/km".format(perKm).replace('.', ',')
            ronKmChip?.visibility = View.VISIBLE
            val col = when (level) {
                2 -> Color.parseColor("#00E676")
                1 -> Color.parseColor("#FFC107")
                else -> Color.parseColor("#FF5252")
            }
            ronKmChip?.setTextColor(col)
            ronKmChip?.setBackgroundResource(if (level == 2) R.drawable.pill_outline else R.drawable.pill_dark)
        } else ronKmChip?.visibility = View.GONE

        if (t.min > 0f) {
            val perHour = t.price / (t.min / 60f)
            ronHChip?.text = "%.0f lei/oră".format(perHour)
            ronHChip?.visibility = View.VISIBLE
        } else ronHChip?.visibility = View.GONE

        val unc = findViewById<View>(R.id.uncertainCard)
        if (t.uncertain || t.inProgress) {
            unc?.visibility = View.VISIBLE
            findViewById<Button>(R.id.btnYes)?.setOnClickListener { confirmTrip(t, true) }
            findViewById<Button>(R.id.btnNo)?.setOnClickListener { confirmTrip(t, false) }
        } else unc?.visibility = View.GONE

        val offerTs = t.offerTs.takeIf { it > 0 } ?: t.ts
        val offerPrice = t.offerPrice.takeIf { it > 0 } ?: t.price
        findViewById<TextView>(R.id.tvTimelineOffer)?.text =
            "${dfTime.format(Date(offerTs))}    ofertă · %.2f lei".format(offerPrice).replace('.', ',')

        val arrivalTv = findViewById<TextView>(R.id.tvTimelineArrival)
        if (t.inProgress && t.min > 0f) {
            arrivalTv?.visibility = View.VISIBLE
            arrivalTv?.text = "${dfTime.format(Date(t.ts + (t.min * 60000).toLong()))}    ai ajuns · %.0f min".format(t.min)
        } else arrivalTv?.visibility = View.GONE

        val finalTv = findViewById<TextView>(R.id.tvTimelineFinal)
        when {
            t.inProgress -> { finalTv?.text = "?    finalul nu s-a văzut"; finalTv?.setTextColor(Color.parseColor("#7A8A7F")) }
            t.uncertain -> { finalTv?.text = "?    finalul nu s-a văzut"; finalTv?.setTextColor(Color.parseColor("#7A8A7F")) }
            t.dead -> { finalTv?.text = "✕    nu s-a făcut"; finalTv?.setTextColor(Color.parseColor("#FF5252")) }
            else -> { finalTv?.text = "${dfTime.format(Date(t.ts))}    final"; finalTv?.setTextColor(Color.parseColor("#F2F5F3")) }
        }

        val paidLabel = findViewById<TextView>(R.id.tvDetailPaidLabel)
        val paidVal = findViewById<TextView>(R.id.tvDetailPaidValue)
        val comLabel = findViewById<TextView>(R.id.tvDetailComLabel)
        val comVal = findViewById<TextView>(R.id.tvDetailCom)
        val netVal = findViewById<TextView>(R.id.tvDetailNet)
        val vsOffer = findViewById<TextView>(R.id.tvDetailVsOffer)

        val grossPaid = t.price + t.com
        when (t.paymentType.lowercase()) {
            "cash" -> paidLabel?.text = "Pasagerul plătește cash"
            "card" -> paidLabel?.text = "Pasagerul plătește cu cardul"
            else -> paidLabel?.text = "Pasagerul plătește"
        }
        paidVal?.text = "%.2f lei".format(grossPaid).replace('.', ',')

        if (t.com < -0.01f) {
            comLabel?.text = "Bolt adaugă în contul tău"
            comVal?.text = "+%.2f lei".format(-t.com).replace('.', ',')
        } else {
            comLabel?.text = "Comision Bolt și impozit reținut de Bolt"
            comVal?.text = "−%.2f lei".format(t.com).replace('.', ',')
        }

        if (t.uncertain || t.inProgress) {
            netVal?.text = "%.2f lei".format(t.price).replace('.', ',')
            vsOffer?.text = "până confirmi"
            vsOffer?.setTextColor(Color.parseColor("#7A8A7F"))
        } else {
            netVal?.text = "%.2f lei".format(t.price).replace('.', ',')
            val diff = t.price - offerPrice
            vsOffer?.text = when {
                Math.abs(diff) < 0.05f -> "la fel"
                diff > 0f -> "+%.2f lei".format(diff).replace('.', ',')
                else -> "−%.2f lei".format(-diff).replace('.', ',')
            }
            vsOffer?.setTextColor(
                if (diff > 0.05f) Color.parseColor("#00E676")
                else if (diff < -0.05f) Color.parseColor("#FF5252")
                else Color.parseColor("#7A8A7F")
            )
        }

        findViewById<Button>(R.id.btnEditSum)?.setOnClickListener { editSum(t) }
        findViewById<Button>(R.id.btnDeleteTrip)?.setOnClickListener { deleteTrip(t) }
    }

    private fun confirmTrip(t: Trips.Trip, done: Boolean) {
        if (done) {
            val ok = Trips.updateStatus(this, t.ts, Trips.ST_COMPLETED)
            if (ok) Toast.makeText(this, "Confirmat: %.2f lei".format(t.price).replace('.', ','), Toast.LENGTH_SHORT).show()
            else Toast.makeText(this, "Eroare", Toast.LENGTH_SHORT).show()
        } else {
            val ok = Trips.updateStatus(this, t.ts, Trips.ST_NOT_DONE)
            if (ok) Toast.makeText(this, "Marcat ca nu s-a făcut", Toast.LENGTH_SHORT).show()
            else Toast.makeText(this, "Eroare", Toast.LENGTH_SHORT).show()
        }
        load()
    }

    private fun editSum(t: Trips.Trip) {
        val input = EditText(this).apply {
            inputType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL
            setText("%.2f".format(t.price).replace('.', ','))
            setSelection(text.length)
        }
        val container = LinearLayout(this).apply {
            setPadding(40, 20, 40, 0)
            addView(input)
        }
        AlertDialog.Builder(this).setTitle("Modifică suma (net după comision)")
            .setView(container)
            .setPositiveButton("Salvează") { _, _ ->
                val newVal = input.text.toString().replace(',', '.').toFloatOrNull()
                if (newVal != null && newVal > 0f) {
                    val ok = Trips.updatePrice(this, t.ts, newVal)
                    if (ok) {
                        Toast.makeText(this, "Actualizat: %.2f lei".format(newVal).replace('.', ','), Toast.LENGTH_SHORT).show()
                        load()
                    } else Toast.makeText(this, "Eroare", Toast.LENGTH_SHORT).show()
                } else Toast.makeText(this, "Sumă invalidă", Toast.LENGTH_SHORT).show()
            }
            .setNegativeButton("Anulează", null).show()
    }

    private fun deleteTrip(t: Trips.Trip) {
        AlertDialog.Builder(this).setTitle("Șterge cursa")
            .setMessage("Ștergi cursa de %.2f lei?".format(t.price).replace('.', ','))
            .setPositiveButton("Da") { _, _ ->
                Trips.deleteLine(this, t.line)
                Toast.makeText(this, "Ștearsă", Toast.LENGTH_SHORT).show()
                finish()
            }
            .setNegativeButton("Nu", null).show()
    }
}
''')

# ========== SUMMARY (cu impozit + Bolt/Uber sub-linii) ==========
w('app/src/main/java/ro/profitride/SummaryActivity.kt', r'''
package ro.profitride
import android.app.AlertDialog
import android.content.Intent
import android.content.SharedPreferences
import android.content.res.ColorStateList
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.view.View
import android.widget.ProgressBar
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import java.text.SimpleDateFormat
import java.util.Calendar
import java.util.Date
import java.util.Locale

class SummaryActivity : AppCompatActivity() {
    private lateinit var period: String
    private lateinit var prefs: SharedPreferences
    private val tabs = arrayOf("DAY", "WEEK", "MONTH", "YEAR")

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        try {
            setContentView(R.layout.activity_summary)
            period = intent.getStringExtra("PERIOADA") ?: "DAY"
            prefs = getSharedPreferences("cfg", MODE_PRIVATE)
            findViewById<TextView>(R.id.btnBack)?.setOnClickListener { finish() }
            findViewById<TextView>(R.id.btnInfo)?.setOnClickListener {
                AlertDialog.Builder(this).setTitle("Sumar").setMessage(
                    "Sumele sunt net după comision. La cash, banii îi primești fizic, dar Bolt reține comisionul din cont.\n\n" +
                    "Calendarul arată zilele lucrate cu inel verde — plin = ținta atinsă, parțial = progres.\n\n" +
                    "Graficul săptămânal arată profitul net pe fiecare zi (Lu–Du) cu procent din țintă.\n\n" +
                    "Impozitul estimat e calculat la 10% din venitul net lunar (PFA). Consultă contabilul pentru cifre exacte."
                ).setPositiveButton("OK", null).show()
            }
            for (i in tabs.indices) {
                val id = when (tabs[i]) {
                    "DAY" -> R.id.tabDay
                    "WEEK" -> R.id.tabWeek
                    "MONTH" -> R.id.tabMonth
                    else -> R.id.tabYear
                }
                findViewById<TextView>(id)?.setOnClickListener {
                    period = tabs[i]
                    updateTabs()
                    load()
                }
            }
            findViewById<TextView>(R.id.tvSumTripsMore)?.setOnClickListener {
                startActivity(Intent(this, TripsActivity::class.java).putExtra("PERIOADA", period))
            }
        } catch (e: Exception) {
            finish()
            return
        }
        updateTabs()
    }

    override fun onResume() {
        super.onResume()
        try { if (::prefs.isInitialized) load() } catch (_: Exception) {}
    }

    private fun updateTabs() {
        for (i in tabs.indices) {
            val id = when (tabs[i]) {
                "DAY" -> R.id.tabDay
                "WEEK" -> R.id.tabWeek
                "MONTH" -> R.id.tabMonth
                else -> R.id.tabYear
            }
            val tv = findViewById<TextView>(id) ?: continue
            val active = tabs[i] == period
            tv.setTextColor(if (active) Color.parseColor("#00E676") else Color.parseColor("#7A8A7F"))
            tv.setTypeface(null, if (active) Typeface.BOLD else Typeface.NORMAL)
            val d = resources.displayMetrics.density
            tv.background = if (active) GradientDrawable().apply {
                setColor(Color.parseColor("#2200E676"))
                setStroke((1.5f * d).toInt(), Color.parseColor("#00E676"))
                cornerRadius = 24f * d
            } else null
        }
    }

    private fun headerTitle(): String {
        val now = Date()
        val ro = Locale("ro", "RO")
        return when (period) {
            "DAY" -> SimpleDateFormat("EEEE, d MMM", ro).format(now).replaceFirstChar { it.uppercase() }
            "WEEK" -> "Săptămâna aceasta"
            "MONTH" -> SimpleDateFormat("MMMM yyyy", ro).format(now).replaceFirstChar { it.uppercase() }
            else -> SimpleDateFormat("yyyy", ro).format(now)
        }
    }

    private fun bigLabel(): String = when (period) {
        "DAY" -> "AZI"
        "WEEK" -> "SĂPTĂMÂNA"
        "MONTH" -> SimpleDateFormat("MMMM", Locale("ro", "RO")).format(Date()).uppercase()
        else -> "ANUL ACESTA"
    }

    private fun load() {
        findViewById<TextView>(R.id.tvSummaryTitle)?.text = headerTitle()

        val st = Trips.stats(this, period)
        val goal = prefs.getFloat("goalDaily", 500f)

        val isDay = period == "DAY"
        val isWeek = period == "WEEK"
        val isMonth = period == "MONTH"
        val isYear = period == "YEAR"

        val calendarGrid = findViewById<CalendarGridView>(R.id.calendarGrid)
        val yearChart = findViewById<BarChartView>(R.id.yearChart)
        val statsCard = findViewById<View>(R.id.statsCard)
        val taxCard = findViewById<View>(R.id.taxCard)
        val cashSplitCard = findViewById<View>(R.id.cashSplitCard)
        val tripsCard = findViewById<View>(R.id.tripsCard)
        val bestRejRow = findViewById<View>(R.id.bestRejRow)
        val kmCard = findViewById<View>(R.id.kmCard)

        calendarGrid?.visibility = if (isMonth) View.VISIBLE else View.GONE
        yearChart?.visibility = if (isYear || isWeek) View.VISIBLE else View.GONE
        statsCard?.visibility = if (isDay) View.GONE else View.VISIBLE
        taxCard?.visibility = if (isMonth || isYear) View.VISIBLE else View.GONE
        cashSplitCard?.visibility = if (isDay) View.VISIBLE else View.GONE
        tripsCard?.visibility = if (isDay) View.VISIBLE else View.GONE
        bestRejRow?.visibility = if (isDay) View.VISIBLE else View.GONE
        kmCard?.visibility = if (isDay) View.VISIBLE else View.GONE

        findViewById<TextView>(R.id.tvBigLabel)?.text = bigLabel()
        findViewById<TextView>(R.id.tvBigAmount)?.text = "%.0f lei".format(st.netAfterFixed)

        val workedDays = Trips.daysWorkedInPeriod(this, period)
        val goalDaysAchieved = countGoalDaysAchieved(period, goal)
        findViewById<TextView>(R.id.tvGoalDays)?.text =
            "$goalDaysAchieved din ${workedDays.size} ${if (workedDays.size == 1) "zi" else "zile"}"

        if (isMonth) {
            val c = Calendar.getInstance()
            val y = c.get(Calendar.YEAR)
            val m = c.get(Calendar.MONTH)
            val monthStart = Calendar.getInstance().apply { set(y, m, 1, 0, 0, 0) }.timeInMillis
            val monthEnd = Calendar.getInstance().apply { set(y, m, 1, 0, 0, 0); add(Calendar.MONTH, 1) }.timeInMillis
            val daily = Trips.dailyNetForMonth(this, monthStart, monthEnd)
            calendarGrid?.setMonth(y, m, daily, goal)
        }

        if (isYear) {
            val months = FloatArray(12)
            val y = Calendar.getInstance().get(Calendar.YEAR)
            for (t in Trips.readAll(this).first) {
                if (!t.completed) continue
                val c = Calendar.getInstance().apply { timeInMillis = t.ts }
                if (c.get(Calendar.YEAR) == y) months[c.get(Calendar.MONTH)] += t.price
            }
            val labels = arrayOf("ian", "feb", "mar", "apr", "mai", "iun", "iul", "aug", "sep", "oct", "noi", "dec")
            val currentMonth = Calendar.getInstance().get(Calendar.MONTH)
            yearChart?.setData(months, labels, null, currentMonth, false)
        } else if (isWeek) {
            val cal = Calendar.getInstance().apply {
                set(Calendar.HOUR_OF_DAY, 0)
                set(Calendar.MINUTE, 0)
                set(Calendar.SECOND, 0)
                set(Calendar.MILLISECOND, 0)
                val dow = get(Calendar.DAY_OF_WEEK)
                val daysToMon = if (dow == Calendar.SUNDAY) 6 else dow - Calendar.MONDAY
                add(Calendar.DAY_OF_YEAR, -daysToMon)
            }
            val weekStart = cal.timeInMillis
            val dayMs = 24L * 60 * 60 * 1000L
            val eff = Trips.effStart(this, "WEEK")
            val byDay = FloatArray(7)

            val weekTrips = Trips.readAll(this).first.filter {
                it.completed && it.ts >= weekStart && it.ts < weekStart + 7 * dayMs
            }
            for (t in weekTrips) {
                if (t.ts < eff) continue
                val idx = ((t.ts - weekStart) / dayMs).toInt().coerceIn(0, 6)
                byDay[idx] += t.price
            }

            val labels = arrayOf("Lu", "Ma", "Mi", "Jo", "Vi", "Sâ", "Du")
            val now = System.currentTimeMillis()
            val highlightIdx = if (now >= weekStart && now < weekStart + 7 * dayMs) {
                ((now - weekStart) / dayMs).toInt().coerceIn(0, 6)
            } else -1

            yearChart?.setData(byDay, labels, if (goal > 0f) goal else null, highlightIdx, true)
        }

        if (!isDay) {
            val pstats = Trips.platformStats(this, period)
            val bolt = pstats["BOLT"]
            val uber = pstats["UBER"]
            findViewById<TextView>(R.id.tvSumBolt)?.text =
                if ((bolt?.count ?: 0) > 0) "%.0f lei · ${bolt!!.count} curse".format(bolt.rev) else "—"
            findViewById<TextView>(R.id.tvSumUber)?.text =
                if ((uber?.count ?: 0) > 0) "%.0f lei · ${uber!!.count} curse".format(uber.rev) else "—"

            val boltPerKm = if ((bolt?.km ?: 0f) > 0f) bolt!!.rev / bolt.km else 0f
            val uberPerKm = if ((uber?.km ?: 0f) > 0f) uber!!.rev / uber.km else 0f
            findViewById<TextView>(R.id.tvSumBoltSub)?.text =
                if ((bolt?.count ?: 0) > 0) "%.2f lei/km mediu".format(boltPerKm).replace('.', ',') else ""
            findViewById<TextView>(R.id.tvSumUberSub)?.text =
                if ((uber?.count ?: 0) > 0) "%.2f lei/km mediu".format(uberPerKm).replace('.', ',') else ""

            val timeTxt = formatDuration(st.min)
            val rateTxt = if (st.min > 0f) " · %.0f lei/oră".format(st.revH / (st.min / 60f)) else ""
            findViewById<TextView>(R.id.tvSumTime)?.text = if (isYear) timeTxt else "$timeTxt$rateTxt"
            findViewById<TextView>(R.id.tvSumKm)?.text = "%.0f km".format(st.km)

            val bestRow = findViewById<TextView>(R.id.tvSumBestDay)?.parent as? View
            if (isYear) {
                bestRow?.visibility = View.GONE
            } else {
                bestRow?.visibility = View.VISIBLE
                val best = computeBestDay(period)
                findViewById<TextView>(R.id.tvSumBestDay)?.text = best ?: "—"
            }
        }

        // Impozit estimat
        if (isMonth || isYear) {
            val venitNet = st.netAfterFixed
            val impozit = venitNet * 0.10f
            val netDupa = venitNet - impozit
            findViewById<TextView>(R.id.tvTaxGross)?.text = "%.2f lei".format(venitNet).replace('.', ',')
            findViewById<TextView>(R.id.tvTaxAmount)?.text = "−%.2f lei".format(impozit).replace('.', ',')
            findViewById<TextView>(R.id.tvTaxNet)?.text = "%.2f lei".format(netDupa).replace('.', ',')
        }

        if (isDay) {
            findViewById<TextView>(R.id.tvSumCash)?.text =
                "cash  %.2f lei".format(st.cashGross).replace('.', ',')
            findViewById<TextView>(R.id.tvSumCard)?.text =
                "card  %.2f lei".format(st.cardNet).replace('.', ',')

            val trips = Trips.readAll(this).first.filter { it.ts >= Trips.startOf("DAY") }
            val boltCount = trips.count { it.platform.equals("BOLT", true) && !it.dead }
            findViewById<TextView>(R.id.tvSumTrips)?.text = "Cursele   ·   Bolt $boltCount"
            findViewById<TextView>(R.id.tvSumTripsBody)?.text = buildDayTripsCompact(trips)
            findViewById<TextView>(R.id.tvSumTripsMore)?.visibility =
                if (trips.isNotEmpty()) View.VISIBLE else View.GONE

            val best = Trips.bestTripToday(this)
            if (best != null) {
                findViewById<TextView>(R.id.tvBestPrice)?.text =
                    "%.2f lei".format(best.price).replace('.', ',')
                val perKm = if (best.totalKm > 0f) best.price / best.totalKm else 0f
                findViewById<TextView>(R.id.tvBestDetail)?.text =
                    "${SimpleDateFormat("HH:mm", Locale.getDefault()).format(Date(best.ts))} · %.2f lei/km"
                        .format(perKm).replace('.', ',')
            } else {
                findViewById<TextView>(R.id.tvBestPrice)?.text = "—"
                findViewById<TextView>(R.id.tvBestDetail)?.text = ""
            }

            val rej = Trips.readRejected(this, Trips.startOf("DAY"))
            if (rej.isNotEmpty()) {
                val avgKm = rej.map { if (it.km > 0f) it.price / it.km else 0f }.average().toFloat()
                findViewById<TextView>(R.id.tvRejAvg)?.text =
                    "%.2f lei/km".format(avgKm).replace('.', ',')
                findViewById<TextView>(R.id.tvRejCount)?.text = "${rej.size} refuzate"
            } else {
                findViewById<TextView>(R.id.tvRejAvg)?.text = "—"
                findViewById<TextView>(R.id.tvRejCount)?.text = "niciuna"
            }

            val completed = trips.filter { it.completed }
            val kmTotal = completed.sumOf { (it.pk + it.tk).toDouble() }.toFloat()
            val kmWithClient = completed.sumOf { it.tk.toDouble() }.toFloat()
            val kmPickup = completed.sumOf { it.pk.toDouble() }.toFloat()

            findViewById<TextView>(R.id.tvKmTotal)?.text = "%.0f km".format(kmTotal)

            val pb = findViewById<ProgressBar>(R.id.pbKm)
            val frac = if (kmTotal > 0f) (kmWithClient / kmTotal * 100f) else 0f
            pb?.progress = frac.toInt().coerceIn(0, 100)
            pb?.progressTintList = ColorStateList.valueOf(Calc.BLUE)
            pb?.progressBackgroundTintList = ColorStateList.valueOf(Color.parseColor("#DDFFFFFF"))

            findViewById<TextView>(R.id.tvKmDetail)?.text =
                "● %.1f km cu client      ● %.1f km până la client".format(kmWithClient, kmPickup)
                    .replace('.', ',')

            val fuel = prefs.getFloat("fuelPrice", 7.5f)
            val cons = prefs.getFloat("consumption", 7f)
            val costPer100 = cons * fuel
            val totalFuelCost = kmTotal / 100f * costPer100

            findViewById<TextView>(R.id.tvKmFuel)?.text =
                "Benzină · %.2f lei la 100 km".format(costPer100).replace('.', ',')
            findViewById<TextView>(R.id.tvKmFuelTotal)?.text = "%.0f lei".format(totalFuelCost)
        }
    }

    private fun formatDuration(min: Float): String {
        val h = (min / 60f).toInt()
        val m = (min % 60f).toInt()
        return if (h > 0) "$h h ${"%02d".format(m)} min" else "$m min"
    }

    private fun countGoalDaysAchieved(period: String, goal: Float): Int {
        if (goal <= 0f) return 0
        val eff = Trips.effStart(this, period)
        val trips = Trips.readAll(this).first.filter { it.ts >= eff && it.completed }
        val byDay = HashMap<Int, Float>()
        for (t in trips) {
            val dk = Trips.dayKey(t.ts)
            byDay[dk] = (byDay[dk] ?: 0f) + t.price
        }
        return byDay.count { it.value >= goal }
    }

    private fun computeBestDay(period: String): String? {
        val eff = Trips.effStart(this, period)
        val trips = Trips.readAll(this).first.filter { it.ts >= eff && it.completed }
        if (trips.isEmpty()) return null
        val byDay = HashMap<Int, Float>()
        val sampleTs = HashMap<Int, Long>()
        for (t in trips) {
            val dk = Trips.dayKey(t.ts)
            byDay[dk] = (byDay[dk] ?: 0f) + t.price
            if (!sampleTs.containsKey(dk)) sampleTs[dk] = t.ts
        }
        val best = byDay.maxByOrNull { it.value } ?: return null
        val ts = sampleTs[best.key] ?: System.currentTimeMillis()
        val df = SimpleDateFormat("d MMM", Locale("ro", "RO"))
        return "${df.format(Date(ts))} · %.2f lei".format(best.value).replace('.', ',')
    }

    private fun buildDayTripsCompact(trips: List<Trips.Trip>): String {
        if (trips.isEmpty()) return "Nicio cursă azi."
        val sorted = trips.sortedByDescending { it.ts }
        val visible = sorted.take(4)
        val sb = StringBuilder()
        val df = SimpleDateFormat("HH:mm", Locale.getDefault())
        for (t in visible) {
            val time = df.format(Date(t.ts))
            val pay = when {
                t.cash -> "cash"
                t.paymentType == Trips.PAY_CARD -> "card"
                else -> "?"
            }
            val km = if (t.totalKm > 0f) "%.1f km".format(t.totalKm).replace('.', ',') else ""
            val route = when {
                t.routeFrom.isNotEmpty() && t.routeTo.isNotEmpty() -> "${t.routeFrom} → ${t.routeTo}"
                t.routeFrom.isNotEmpty() -> "din ${t.routeFrom}"
                t.routeTo.isNotEmpty() -> "spre ${t.routeTo}"
                else -> ""
            }
            sb.append("$time   [$pay]  $km\n")
            if (route.isNotEmpty()) sb.append("        $route\n")
            when {
                t.dead -> sb.append("        —  nu s-a făcut\n")
                t.inProgress -> sb.append("        %.2f lei  ·  în curs\n".format(t.price).replace('.', ','))
                else -> {
                    val perKm = if (t.totalKm > 0f) t.price / t.totalKm else 0f
                    sb.append("        %.2f lei  ·  %.2f lei/km\n".format(t.price, perKm).replace('.', ','))
                }
            }
            sb.append("\n")
        }
        if (sorted.size > 4) sb.append("... și încă ${sorted.size - 4} curse\n")
        return sb.toString().trimEnd()
    }
}
''')

# ========== HOURS ACTIVITY ==========
w('app/src/main/java/ro/profitride/HoursActivity.kt', r'''
package ro.profitride
import android.content.res.ColorStateList
import android.graphics.Color
import android.os.Bundle
import android.widget.ProgressBar
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class HoursActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        try {
            setContentView(R.layout.activity_hours)
            findViewById<TextView>(R.id.btnBack)?.setOnClickListener { finish() }
            load()
        } catch (e: Exception) { finish() }
    }

    override fun onResume() { super.onResume(); try { load() } catch (_: Exception) {} }

    private fun fmt(min: Float): String {
        val h = (min / 60f).toInt(); val m = (min % 60f).toInt()
        return "%d h %02d min".format(h, m)
    }

    private fun load() {
        val p = getSharedPreferences("cfg", MODE_PRIVATE)
        val goalDaily = p.getFloat("goalDaily", 500f)
        val goalHours = p.getFloat("goalHours", 8f)
        val targetRate = if (goalHours > 0f) goalDaily / goalHours else 0f

        val df = SimpleDateFormat("EEEE, d MMM", Locale("ro", "RO"))
        findViewById<TextView>(R.id.tvHoursDate)?.text = df.format(Date()).replaceFirstChar { it.uppercase() }

        val split = Trips.timeSplitToday(this)
        val st = Trips.stats(this, "DAY")

        val rateNow = if (split.elapsedMin > 0f) st.netAfterFixed / (split.elapsedMin / 60f) else 0f
        findViewById<TextView>(R.id.tvRateBig)?.text = "%.0f".format(rateNow)

        findViewById<TextView>(R.id.tvTotalLine)?.text =
            "Ai făcut %.2f lei în %s la drum.".format(st.netAfterFixed, fmt(split.elapsedMin)).replace('.', ',')

        val trips = Trips.readAll(this).first.filter { it.ts >= Trips.startOf("DAY") && it.completed }
        val extra = trips.sumOf { t -> Math.max(0f, t.price - t.offerPrice).toDouble() }.toFloat()
        if (extra > 0.01f) {
            findViewById<TextView>(R.id.tvTipLine)?.text =
                "Din ei, %.2f lei sunt bacșiș sau în plus față de curse.".format(extra).replace('.', ',')
        } else {
            findViewById<TextView>(R.id.tvTipLine)?.text = "Fără bacșiș sau plusuri față de ofertă."
        }

        findViewById<TextView>(R.id.tvTargetLine)?.text = "Ținta ta: %.0f lei/oră".format(targetRate)

        val sevenDaysAgo = System.currentTimeMillis() - 7L * 24 * 60 * 60 * 1000L
        val week = Trips.readAll(this).first.filter { it.ts >= sevenDaysAgo && it.completed }
        val weekNet = week.sumOf { it.price.toDouble() }.toFloat()
        val weekMin = week.sumOf { it.min.toDouble() }.toFloat()
        val avg7 = if (weekMin > 0f) weekNet / (weekMin / 60f) else 0f
        findViewById<TextView>(R.id.tvAvg7Line)?.text =
            if (avg7 > 0f) "↓ media ta pe 7 zile: %.0f".format(avg7) else ""

        findViewById<TextView>(R.id.tvWithClient)?.text = "Cu client ${fmt(split.cuClientMin)}"
        findViewById<TextView>(R.id.tvWithoutClient)?.text = "Fără client ${fmt(split.faraClientMin)}"
        val pct = if (split.elapsedMin > 0f) (split.cuClientMin / split.elapsedMin * 100f) else 0f
        findViewById<ProgressBar>(R.id.pbClient)?.let {
            it.progress = pct.toInt().coerceIn(0, 100)
            it.progressTintList = ColorStateList.valueOf(Calc.AMBER)
            it.progressBackgroundTintList = ColorStateList.valueOf(Color.parseColor("#3A444E"))
        }

        val hourly = Trips.hourlyToday(this)
        val labels = Array(24) { i -> if (i in 6..22 && i % 2 == 0) i.toString() else "" }
        val highlightIdx = hourly.indices.maxByOrNull { hourly[it] }?.takeIf { hourly[it] > 0f } ?: -1
        findViewById<BarChartView>(R.id.chartHours)?.setData(hourly, labels, if (targetRate > 0f) targetRate else null, highlightIdx, false)
        findViewById<TextView>(R.id.tvChartLegend)?.text =
            if (targetRate > 0f) "--- %.0f lei pe oră: ținta de %.0f lei împărțită la %.0f ore".format(targetRate, goalDaily, goalHours)
            else ""

        val thirtyDaysAgo = System.currentTimeMillis() - 30L * 24 * 60 * 60 * 1000L
        val monthTrips = Trips.readAll(this).first.filter { it.ts >= thirtyDaysAgo && it.completed }
        if (monthTrips.size < 10) {
            findViewById<TextView>(R.id.tvBestHoursBody)?.text =
                "După câteva zile de lucru îți arătăm aici orele în care câștigi cel mai bine."
        } else {
            val byHour = FloatArray(24)
            val c = java.util.Calendar.getInstance()
            for (t in monthTrips) { c.timeInMillis = t.ts; byHour[c.get(java.util.Calendar.HOUR_OF_DAY)] += t.price }
            val best = byHour.indices.sortedByDescending { byHour[it] }.take(3).filter { byHour[it] > 0f }
            val sb = StringBuilder()
            for (h in best) sb.append("%02d:00 → %.0f lei/oră\n".format(h, byHour[h]))
            findViewById<TextView>(R.id.tvBestHoursBody)?.text = sb.toString().trimEnd()
        }
    }
}
''')

# ========== CASH ACTIVITY ==========
w('app/src/main/java/ro/profitride/CashActivity.kt', r'''
package ro.profitride
import android.content.Intent
import android.content.res.ColorStateList
import android.graphics.Color
import android.os.Bundle
import android.widget.ProgressBar
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class CashActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        try {
            setContentView(R.layout.activity_cash)
            findViewById<TextView>(R.id.btnBack)?.setOnClickListener { finish() }
            findViewById<TextView>(R.id.tvCashLink)?.setOnClickListener {
                startActivity(Intent(this, TripsActivity::class.java)
                    .putExtra("PERIOADA", "DAY")
                    .putExtra("FILTER", "cash"))
            }
            load()
        } catch (e: Exception) { finish() }
    }

    override fun onResume() { super.onResume(); try { load() } catch (_: Exception) {} }

    private fun load() {
        val df = SimpleDateFormat("EEEE, d MMM", Locale("ro", "RO"))
        findViewById<TextView>(R.id.tvCashDate)?.text = df.format(Date()).replaceFirstChar { it.uppercase() }

        val st = Trips.stats(this, "DAY")
        findViewById<TextView>(R.id.tvCashInHand)?.text = "%.2f".format(st.cashGross).replace('.', ',')
        findViewById<TextView>(R.id.tvCashInApp)?.text = "%.2f".format(st.appBalance).replace('.', ',')
        findViewById<TextView>(R.id.tvCashTotal)?.text = "%.2f lei".format(st.rev).replace('.', ',')

        val total = st.rev
        val cashPct = if (total > 0f) (st.cashGross / total * 100f) else 0f
        findViewById<ProgressBar>(R.id.pbCashSplit)?.let {
            it.progress = cashPct.toInt().coerceIn(0, 100)
            it.progressTintList = ColorStateList.valueOf(Calc.GREEN)
            it.progressBackgroundTintList = ColorStateList.valueOf(Color.parseColor("#CCF2F5F3"))
        }

        val cashTrips = Trips.cashTripsToday(this)
        findViewById<TextView>(R.id.tvCashRecon)?.text =
            "Numără banii din mână: ar trebui să ai %.2f lei. Dacă nu se potrivește, vezi cursele cash (${cashTrips.size}).".format(st.cashGross).replace('.', ',')
    }
}
''')# ========== OFFER READER ==========
w('app/src/main/java/ro/profitride/OfferReader.kt', r'''
package ro.profitride

import android.accessibilityservice.AccessibilityService
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.graphics.Color
import android.graphics.PixelFormat
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.os.VibrationEffect
import android.os.Vibrator
import android.os.VibratorManager
import android.speech.tts.TextToSpeech
import android.view.Gravity
import android.view.MotionEvent
import android.view.View
import android.view.WindowManager
import android.view.accessibility.AccessibilityEvent
import android.view.accessibility.AccessibilityNodeInfo
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast
import androidx.core.app.NotificationCompat
import androidx.core.content.ContextCompat
import java.io.File
import java.util.Locale

class OfferReader : AccessibilityService() {

    companion object {
        @Volatile var isStopped = false
            set(value) {
                field = value
                try { instance?.onStopChanged() } catch (_: Throwable) {}
            }
        @Volatile var instance: OfferReader? = null
        private val PKGS = listOf("ee.mtakso", "com.ubercab", "com.mytaxi", "com.clever")
        private const val DEDUP_MS = 60_000L
        private const val HASH_MS = 300L
        private const val MAX_LOG = 500_000L
        private const val STALE_PENDING_MS = 120_000L
        private const val REOFFER_MS = 15_000L
        private const val COMPLETION_TIMEOUT = 3 * 60 * 60 * 1000L
        private const val FINISH_FALLBACK_MS = 15_000L
        private const val CONFIRM_SWIPE_TIMEOUT = 90_000L
        private const val STUCK_ALERT_MS = 30 * 60 * 1000L
        private const val STUCK_ALERT_CHANNEL = "stuck_trip_alert"
        private const val STUCK_ALERT_ID = 9001
    }

    private var overlay: View? = null
    private var sideBarView: View? = null
    private var sidePanelView: View? = null
    private var wm: WindowManager? = null
    private val handler = Handler(Looper.getMainLooper())
    private var tts: TextToSpeech? = null
    private var vibrator: Vibrator? = null

    private var awaitingCompletion: Boolean = false
    private var lastSavedTs: Long = 0L
    private var lastOfferPrice: Float = 0f
    private var lastPaymentType: String = "card"
    private var finishClickedAt: Long = 0L
    private var pendingCashGross: Float = 0f
    private var arrivalDetectedAt: Long = 0L

    private var awaitingConfirmSwipe: Boolean = false
    private var confirmScreenAt: Long = 0L
    private var pendingConfirmTotal: Float = 0f
    private var pendingConfirmCash: Float = 0f
    private var pendingConfirmAdds: Float = 0f
    private var confirmSwipeSeenAt: Long = 0L

    private var pendingOffer: OfferParser.Offer? = null
    private var pendingAt: Long = 0L
    private var lastOfferKey = ""
    private var lastOfferAt: Long = 0L
    private var lastTextHash = 0
    private var lastTextTime = 0L
    private var lastOfferScreenText = ""
    private var lastStuckAlertAt: Long = 0L

    private val completionTimeout = Runnable {
        if (lastSavedTs > 0) {
            val oldest = Trips.firstInProgress(this)
            if (oldest != null) {
                Trips.updateStatus(this, oldest.ts, Trips.ST_COMPLETED)
                log("TIMEOUT -> COMPLETED oldest: ${oldest.price}")
                handler.postDelayed(completionTimeout, 500L)
            } else {
                resetCompletionState()
            }
        }
    }

    private val stuckAlertRunnable = object : Runnable {
        override fun run() {
            try {
                val oldest = Trips.firstInProgress(this@OfferReader)
                if (oldest != null) {
                    val age = System.currentTimeMillis() - oldest.ts
                    if (age > STUCK_ALERT_MS && System.currentTimeMillis() - lastStuckAlertAt > 15 * 60 * 1000L) {
                        sendStuckNotification(oldest)
                        lastStuckAlertAt = System.currentTimeMillis()
                    }
                }
            } catch (_: Throwable) {}
            handler.postDelayed(this, 60_000L)
        }
    }

    private val autoDismiss = Runnable { removeOverlay() }

    private val REGEX_RAMANE = Regex("""(?:rămâne|ramane)[^\d]{0,40}(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron)""", RegexOption.IGNORE_CASE)
    private val REGEX_PLATESTE = Regex("""(?:plătește|plateste|va plăti|va plati|plătească|plateasca)[^\d]{0,40}(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron)""", RegexOption.IGNORE_CASE)
    private val REGEX_PRIMESTI = Regex("""(?:primești|primesti)[^\d]{0,40}(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron)""", RegexOption.IGNORE_CASE)
    private val REGEX_INCASAT = Regex("""(?:ai încasat|ai incasat|de încasat|de incasat)[^\d]{0,40}(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron)""", RegexOption.IGNORE_CASE)
    private val REGEX_COM = Regex("""comision[^\d]{0,80}[−\-]?(\d+(?:[.,]\d{1,2})?)""", RegexOption.IGNORE_CASE)
    private val REGEX_ANY_RON = Regex("""(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron)""", RegexOption.IGNORE_CASE)
    private val REGEX_COMP = Regex("""(?:compensa\w*|despăgub\w*|despagub\w*)\b[^\d]{0,30}(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron)""", RegexOption.IGNORE_CASE)
    private val REGEX_TOTAL_TARIF = Regex("""total[^\d]{0,15}(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron)""", RegexOption.IGNORE_CASE)
    private val REGEX_COLECTEAZA = Regex("""(?:colecteaz[ăa][^\d]{0,40}(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron))|(?:(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron)\s*colecteaz)""", RegexOption.IGNORE_CASE)
    private val REGEX_BOLT_ADAUGA = Regex("""(?:bolt\s+adaug[ăa][^\d]{0,40}(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron))|(?:(\d+(?:[.,]\d{1,2})?)\s*(?:lei|ron)\s*bolt\s+adaug)""", RegexOption.IGNORE_CASE)

    private val COMPLETION_MARKERS = listOf(
        "cursa s-a încheiat", "cursa s-a incheiat",
        "cursa s-a terminat",
        "cursă încheiată", "cursa incheiata",
        "cursă terminată", "cursa terminata",
        "cursă finalizată", "cursa finalizata",
        "călătorie finalizată", "calatorie finalizata",
        "sumar cursă", "sumar cursa",
        "total de plată", "total de plata",
        "suma de plată", "suma de plata",
        "rămâne după comision", "ramane dupa comision",
        "pasagerul plătește", "pasagerul plateste",
        "pasagerul va plăti", "pasagerul va plati",
        "clientul va plăti", "clientul va plati",
        "ai încasat", "ai incasat",
        "de încasat", "de incasat",
        "încasat numerar", "incasat numerar",
        "încasează numerar", "incaseaza numerar",
        "încasează plata", "incaseaza plata",
        "trip complete", "trip ended", "trip summary",
        "trip finished", "ride complete", "ride ended",
        "cash collected",
        "ai terminat cursa", "ai terminat"
    )

    private val CANCEL_MARKERS = listOf(
        "cursa a fost anulată", "cursa a fost anulata",
        "cursă anulată", "cursa anulata",
        "pasagerul a anulat",
        "călătoria a fost anulată", "calatoria a fost anulata",
        "anulată de pasager", "anulata de pasager",
        "anulată de client", "anulata de client",
        "ride cancelled", "ride canceled",
        "trip cancelled", "trip canceled",
        "ride was cancelled", "trip was cancelled"
    )

    private fun isOfficial(p: String) = PKGS.any { p.startsWith(it) }

    private fun log(m: String) {
        try {
            val f = File(filesDir, "debug.txt")
            if (f.exists() && f.length() > MAX_LOG) f.delete()
            f.appendText("${System.currentTimeMillis()}: $m\n")
        } catch (_: Throwable) {}
    }

    private fun resetCompletionState() {
        awaitingCompletion = false
        finishClickedAt = 0L
        pendingCashGross = 0f
        arrivalDetectedAt = 0L
        awaitingConfirmSwipe = false
        confirmScreenAt = 0L
        pendingConfirmTotal = 0f
        pendingConfirmCash = 0f
        pendingConfirmAdds = 0f
        confirmSwipeSeenAt = 0L
        handler.removeCallbacks(completionTimeout)
        handler.removeCallbacks(confirmSwipeFallback)
        pendingOffer = null
        lastOfferKey = ""
        lastOfferScreenText = ""
    }

    private val confirmSwipeFallback = Runnable {
        if (awaitingConfirmSwipe) {
            finalizeCompensatedOrConfirmRide(null)
        }
    }

    private val screenOff = object : BroadcastReceiver() {
        override fun onReceive(c: Context?, i: Intent?) {
            if (i?.action == Intent.ACTION_SCREEN_OFF) {
                removeOverlay()
                removeSidePanel()
            }
        }
    }

    private val notificationAction = object : BroadcastReceiver() {
        override fun onReceive(c: Context?, i: Intent?) {
            try {
                if (i?.action == "ro.profitride.ACTION_CONFIRM_STUCK") {
                    val oldest = Trips.firstInProgress(this@OfferReader)
                    if (oldest != null) {
                        Trips.updateStatus(this@OfferReader, oldest.ts, Trips.ST_COMPLETED)
                        log("NOTIF CONFIRM: ${oldest.ts} ${oldest.price}")
                        Toast.makeText(this@OfferReader, "Cursă confirmată: %.2f lei".format(oldest.price).replace('.', ','), Toast.LENGTH_SHORT).show()
                        notificationManagerCancel()
                    }
                }
            } catch (_: Throwable) {}
        }
    }

    private fun notificationManagerCancel() {
        try {
            val nm = getSystemService(NOTIFICATION_SERVICE) as NotificationManager
            nm.cancel(STUCK_ALERT_ID)
        } catch (_: Throwable) {}
    }

    override fun onServiceConnected() {
        super.onServiceConnected()
        try {
            instance = this
            wm = getSystemService(WINDOW_SERVICE) as WindowManager
            vibrator = if (Build.VERSION.SDK_INT >= 31)
                (getSystemService(VIBRATOR_MANAGER_SERVICE) as VibratorManager).defaultVibrator
            else @Suppress("DEPRECATION") getSystemService(VIBRATOR_SERVICE) as Vibrator
            tts = TextToSpeech(this) { if (it == TextToSpeech.SUCCESS) tts?.language = Locale("ro", "RO") }
            try {
                ContextCompat.registerReceiver(this, screenOff, IntentFilter(Intent.ACTION_SCREEN_OFF), ContextCompat.RECEIVER_NOT_EXPORTED)
                ContextCompat.registerReceiver(this, notificationAction, IntentFilter("ro.profitride.ACTION_CONFIRM_STUCK"), ContextCompat.RECEIVER_NOT_EXPORTED)
            } catch (_: Throwable) {}
            if (!isStopped) showSideBar()

            val oldest = Trips.firstInProgress(this)
            if (oldest != null) {
                awaitingCompletion = true
                lastSavedTs = oldest.ts
                lastOfferPrice = oldest.price
                lastPaymentType = oldest.paymentType
                log("RESTORED IN_PROGRESS: ts=${oldest.ts} price=${oldest.price}")
            }

            handler.removeCallbacks(stuckAlertRunnable)
            handler.postDelayed(stuckAlertRunnable, 60_000L)

            log("SERVICE START")
        } catch (_: Throwable) {}
    }

    private fun sendStuckNotification(t: Trips.Trip) {
        try {
            val nm = getSystemService(NOTIFICATION_SERVICE) as NotificationManager
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                nm.createNotificationChannel(
                    NotificationChannel(STUCK_ALERT_CHANNEL, "Curse nesigure", NotificationManager.IMPORTANCE_HIGH)
                )
            }
            val confirmIntent = PendingIntent.getBroadcast(
                this, 1,
                Intent("ro.profitride.ACTION_CONFIRM_STUCK").setPackage(packageName),
                if (Build.VERSION.SDK_INT >= 23) PendingIntent.FLAG_IMMUTABLE else 0
            )
            val openIntent = PendingIntent.getActivity(
                this, 2,
                Intent(this, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK),
                if (Build.VERSION.SDK_INT >= 23) PendingIntent.FLAG_IMMUTABLE else 0
            )
            val n = NotificationCompat.Builder(this, STUCK_ALERT_CHANNEL)
                .setSmallIcon(android.R.drawable.ic_dialog_alert)
                .setContentTitle("Cursă nesigură: %.2f lei".format(t.price).replace('.', ','))
                .setContentText("Cursa de la ${java.text.SimpleDateFormat("HH:mm", Locale.getDefault()).format(java.util.Date(t.ts))} nu s-a închis automat. Confirmă?")
                .setPriority(NotificationCompat.PRIORITY_HIGH)
                .setAutoCancel(true)
                .setContentIntent(openIntent)
                .addAction(0, "Confirmă", confirmIntent)
                .addAction(0, "Vezi cursele", openIntent)
                .build()
            nm.notify(STUCK_ALERT_ID, n)
            log("STUCK NOTIF sent for ts=${t.ts}")
        } catch (_: Throwable) {}
    }

    fun showSideBar() {
        if (sideBarView != null) return
        if (isStopped) return
        try {
            val d = resources.displayMetrics.density
            val bar = View(this).apply {
                setBackgroundColor(Color.parseColor("#00E676"))
                setOnClickListener { toggleSidePanel() }
            }
            val t = if (Build.VERSION.SDK_INT >= 26) WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
                    else @Suppress("DEPRECATION") WindowManager.LayoutParams.TYPE_PHONE
            val p = WindowManager.LayoutParams(
                (6 * d).toInt(), (120 * d).toInt(), t,
                WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE or WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL,
                PixelFormat.TRANSLUCENT
            )
            p.gravity = Gravity.START or Gravity.CENTER_VERTICAL
            wm?.addView(bar, p)
            sideBarView = bar
        } catch (_: Throwable) {}
    }

    private fun removeSideBar() {
        try { sideBarView?.let { wm?.removeView(it) } } catch (_: Throwable) {}
        sideBarView = null
    }

    private fun onStopChanged() {
        try {
            if (isStopped) {
                removeOverlay()
                removeSidePanel()
                removeSideBar()
            } else {
                showSideBar()
            }
        } catch (_: Throwable) {}
    }

    private fun toggleSidePanel() {
        if (sidePanelView != null) removeSidePanel() else showSidePanel()
    }

    private fun showSidePanel() {
        if (sidePanelView != null) return
        try {
            val d = resources.displayMetrics.density
            val panel = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                background = GradientDrawable().apply {
                    setColor(Color.parseColor("#F0111111"))
                    cornerRadius = 20f * d
                    setStroke((2 * d).toInt(), Color.parseColor("#00E676"))
                }
                setPadding((16 * d).toInt(), (16 * d).toInt(), (16 * d).toInt(), (16 * d).toInt())
            }

            panel.addView(TextView(this).apply {
                text = "ProfitRide"
                setTextColor(Color.parseColor("#00E676"))
                textSize = 16f
                typeface = Typeface.DEFAULT_BOLD
                setPadding(0, 0, 0, (10 * d).toInt())
            })

            // Buton galben "Confirmă ultima cursă" dacă e stuck > 5 min
            val stuck = Trips.firstInProgress(this)
            if (stuck != null) {
                val ageMin = ((System.currentTimeMillis() - stuck.ts) / 60_000L).toInt()
                if (ageMin >= 5) {
                    panel.addView(TextView(this).apply {
                        text = "⚠ Cursa de la ${java.text.SimpleDateFormat("HH:mm", Locale.getDefault()).format(java.util.Date(stuck.ts))} nu s-a închis"
                        setTextColor(Color.parseColor("#FFC107"))
                        textSize = 11f
                        setPadding(0, 0, 0, (6 * d).toInt())
                    })
                    panel.addView(Button(this).apply {
                        text = "Confirmă %.2f lei".format(stuck.price).replace('.', ',')
                        setTextColor(Color.BLACK)
                        textSize = 13f
                        typeface = Typeface.DEFAULT_BOLD
                        background = GradientDrawable().apply {
                            setColor(Color.parseColor("#FFC107"))
                            cornerRadius = 30f * d
                        }
                        setOnClickListener {
                            Trips.updateStatus(this@OfferReader, stuck.ts, Trips.ST_COMPLETED)
                            log("MANUAL CONFIRM: ${stuck.ts} ${stuck.price}")
                            Toast.makeText(this@OfferReader, "Confirmat: %.2f lei".format(stuck.price).replace('.', ','), Toast.LENGTH_SHORT).show()
                            removeSidePanel()
                        }
                    })
                    panel.addView(TextView(this).apply {
                        text = " "
                        textSize = 4f
                    })
                }
            }

            val st = Trips.stats(this, "DAY")
            val split = Trips.timeSplitToday(this)
            val hours = (split.elapsedMin / 60f).toInt()
            val mins = (split.elapsedMin % 60f).toInt()

            panel.addView(TextView(this).apply {
                text = buildString {
                    append("Azi:\n")
                    append("Profit net: ${"%.2f".format(st.netAfterFixed)} lei\n")
                    append("Curse: ${st.count}\n")
                    append("La drum: $hours h ${"%02d".format(mins)} min\n")
                    append("Cash: ${"%.0f".format(st.cashGross)} lei")
                }
                setTextColor(Color.WHITE)
                textSize = 13f
                setPadding(0, 0, 0, (12 * d).toInt())
            })

            // ULTIMA CURSĂ
            val allToday = Trips.readAll(this).first.filter { it.ts >= Trips.startOf("DAY") }
            val last = allToday.maxByOrNull { it.ts }
            if (last != null) {
                val dfTime = java.text.SimpleDateFormat("HH:mm", java.util.Locale.getDefault())
                val timeStr = dfTime.format(java.util.Date(last.ts))
                val statusColor = when {
                    last.inProgress -> Color.parseColor("#FFC107")
                    last.dead -> Color.parseColor("#FF5252")
                    else -> Color.parseColor("#00E676")
                }
                val statusText = when {
                    last.inProgress -> "ÎN CURS"
                    last.dead -> "ANULATĂ"
                    else -> "FINALIZATĂ"
                }
                val payLabel = when {
                    last.cash -> "cash"
                    last.paymentType == Trips.PAY_CARD -> "card"
                    else -> "plată ?"
                }

                panel.addView(TextView(this).apply {
                    text = "ULTIMA CURSĂ · $timeStr"
                    setTextColor(Color.parseColor("#7A8A7F"))
                    textSize = 11f
                    typeface = Typeface.DEFAULT_BOLD
                    setPadding(0, 0, 0, (4 * d).toInt())
                })

                panel.addView(TextView(this).apply {
                    text = "%.2f lei".format(last.price).replace('.', ',')
                    setTextColor(statusColor)
                    textSize = 22f
                    typeface = Typeface.DEFAULT_BOLD
                })

                panel.addView(TextView(this).apply {
                    text = buildString {
                        append("${last.platform} · $payLabel\n")
                        append(statusText)
                        if (last.completed && last.totalKm > 0f) {
                            val perKm = last.price / last.totalKm
                            append(" · %.1f km · %.2f lei/km".format(last.totalKm, perKm).replace('.', ','))
                        }
                    }
                    setTextColor(Color.parseColor("#7A8A7F"))
                    textSize = 11f
                    setPadding(0, (4 * d).toInt(), 0, (14 * d).toInt())
                })
            } else {
                panel.addView(TextView(this).apply {
                    text = "Nicio cursă încă azi"
                    setTextColor(Color.parseColor("#7A8A7F"))
                    textSize = 12f
                    setPadding(0, 0, 0, (14 * d).toInt())
                })
            }

            fun addBtn(text: String, color: Int, onClick: () -> Unit) {
                panel.addView(Button(this).apply {
                    this.text = text
                    setTextColor(Color.WHITE)
                    textSize = 13f
                    background = GradientDrawable().apply {
                        setColor(color)
                        cornerRadius = 30f * d
                    }
                    setOnClickListener { onClick() }
                })
            }

            addBtn("Sumar", Color.parseColor("#4CAF50")) {
                removeSidePanel()
                openActivity(SummaryActivity::class.java, "DAY")
            }
            addBtn("Curse azi", Color.parseColor("#009688")) {
                removeSidePanel()
                openActivity(TripsActivity::class.java, "DAY")
            }
            addBtn("Setări", Color.parseColor("#2196F3")) {
                removeSidePanel()
                openActivity(SettingsActivity::class.java, null)
            }
            addBtn("Oprește", Color.parseColor("#B71C1C")) {
                isStopped = true
            }

            val t = if (Build.VERSION.SDK_INT >= 26) WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
                    else @Suppress("DEPRECATION") WindowManager.LayoutParams.TYPE_PHONE
            val lp = WindowManager.LayoutParams(
                (280 * d).toInt(), WindowManager.LayoutParams.WRAP_CONTENT, t,
                WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE, PixelFormat.TRANSLUCENT
            )
            lp.gravity = Gravity.START or Gravity.CENTER_VERTICAL
            lp.x = (16 * d).toInt()
            wm?.addView(panel, lp)
            sidePanelView = panel
        } catch (_: Throwable) {}
    }

    private fun removeSidePanel() {
        try { sidePanelView?.let { wm?.removeView(it) } } catch (_: Throwable) {}
        sidePanelView = null
    }

    private fun openActivity(cls: Class<*>, period: String?) {
        try {
            val i = Intent(this, cls).apply {
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                if (period != null) putExtra("PERIOADA", period)
            }
            startActivity(i)
        } catch (_: Exception) {}
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (isStopped || event == null) return
        try {
            val pkg = event.packageName?.toString()?.lowercase() ?: return
            if (!isOfficial(pkg)) return
            val platform = OfferParser.platformFor(pkg)
            val now = System.currentTimeMillis()

            val evType = event.eventType
            val evText = buildString {
                event.text?.forEach { append(it).append(' ') }
                event.source?.text?.let { append(it).append(' ') }
                event.source?.contentDescription?.let { append(it).append(' ') }
            }.replace(Regex("\\s+"), " ").trim().lowercase()

            if (evType == AccessibilityEvent.TYPE_VIEW_CLICKED) {
                if (awaitingConfirmSwipe) {
                    if (evText.contains("confirm") || evText.contains("tarif") || evText.contains("continu")) {
                        confirmSwipeSeenAt = now
                        finalizeCompensatedOrConfirmRide(null)
                        return
                    } else if (evText.contains("raporteaz") || evText.contains("problem")) {
                        return
                    }
                }
                handleClick(event, platform, now)
                return
            }

            if (evType == AccessibilityEvent.TYPE_VIEW_SCROLLED && awaitingConfirmSwipe) {
                confirmSwipeSeenAt = now
                handler.removeCallbacks(confirmSwipeFallback)
                handler.postDelayed(confirmSwipeFallback, 1200L)
                return
            }

            val windowTexts = extractWindowTexts()
            val combined = windowTexts.joinToString(" ").replace(Regex("\\s+"), " ").trim().lowercase()
            if (combined.isEmpty()) return

            val h = combined.hashCode()
            if (h == lastTextHash && now - lastTextTime < HASH_MS) return
            lastTextHash = h
            lastTextTime = now

            var offerText: String? = null
            for (wt in windowTexts) {
                if (isOfferWindowText(wt)) {
                    offerText = wt
                    break
                }
            }

            if (awaitingCompletion && isConfirmTarifScreen(combined)) {
                if (!awaitingConfirmSwipe) {
                    parseConfirmTarifAmounts(combined)
                    awaitingConfirmSwipe = true
                    confirmScreenAt = now
                    finishClickedAt = now
                    log("CONFIRM TARIF screen detected")
                } else if (pendingConfirmTotal <= 0f) {
                    parseConfirmTarifAmounts(combined)
                }
                if (confirmSwipeSeenAt > 0 && now - confirmSwipeSeenAt > 1500L) {
                    finalizeCompensatedOrConfirmRide(combined)
                    return
                }
                return
            }

            if (awaitingConfirmSwipe && !isConfirmTarifScreen(combined)) {
                log("LEFT CONFIRM TARIF screen -> finalize")
                finalizeCompensatedOrConfirmRide(combined)
                return
            }

            if (awaitingCompletion && isCancelScreen(combined)) {
                handleCancel(combined, now)
                return
            }

            if (awaitingCompletion && offerText == null && isCompletionScreen(combined)) {
                handleCompletion(combined, now)
                return
            }

            if (offerText != null) {
                lastOfferScreenText = offerText
                val parsed = OfferParser.parse(offerText, avgSpeed())
                if (parsed != null) {
                    handleOffer(parsed.copy(platform = platform), now, platform)
                }
            } else if (awaitingCompletion && lastSavedTs > 0 && finishClickedAt > 0 &&
                now - finishClickedAt > FINISH_FALLBACK_MS && !awaitingConfirmSwipe) {
                handleCompletion("fallback", now)
            } else if (awaitingCompletion && !isCompletionScreen(combined) && !isCancelScreen(combined) &&
                offerText == null && combined.length > 30) {
                // Colector ecrane necunoscute - util pentru debugging patterns noi
                if (now - lastSavedTs > 30_000L && now - lastSavedTs < 10 * 60_000L) {
                    Trips.addUnknownScreen(this, combined)
                }
            }
        } catch (e: Throwable) {
            log("EVT ERR: ${e.message?.take(60)}")
        }
    }

    private fun extractWindowTexts(): List<String> {
        val out = ArrayList<String>()
        try {
            windows?.forEach { w ->
                val root = w.root ?: return@forEach
                val pkg = root.packageName?.toString()?.lowercase() ?: return@forEach
                if (!isOfficial(pkg)) return@forEach
                val sb = StringBuilder()
                collect(root, sb, 0)
                val txt = sb.toString().replace(Regex("\\s+"), " ").trim().lowercase()
                if (txt.isNotEmpty()) out.add(txt)
            }
        } catch (_: Throwable) {}
        if (out.isEmpty()) {
            val root = rootInActiveWindow ?: return emptyList()
            val sb = StringBuilder()
            collect(root, sb, 0)
            val txt = sb.toString().replace(Regex("\\s+"), " ").trim().lowercase()
            if (txt.isNotEmpty()) out.add(txt)
        }
        return out
    }

    private fun collect(n: AccessibilityNodeInfo?, b: StringBuilder, d: Int) {
        if (n == null || d > 40 || b.length > 20000) return
        n.text?.toString()?.trim()?.let { if (it.isNotEmpty()) b.append(it).append(' ') }
        n.contentDescription?.toString()?.trim()?.let { if (it.isNotEmpty()) b.append(it).append(' ') }
        for (i in 0 until n.childCount) collect(n.getChild(i), b, d + 1)
    }

    private fun isOfferWindowText(t: String): Boolean {
        if (t.isEmpty()) return false
        val isCompletion = COMPLETION_MARKERS.any { t.contains(it) } ||
                           REGEX_RAMANE.containsMatchIn(t) ||
                           REGEX_INCASAT.containsMatchIn(t) ||
                           t.contains("confirmă tariful") || t.contains("confirma tariful")
        if (isCompletion) return false

        val hasAccept = t.contains("accept") || t.contains("confirm") || t.contains("selecteaz") || t.contains("ia cursa")
        val hasTriple = t.contains("km") && t.contains("min") &&
                        (t.contains("ron") || t.contains("lei"))
        val isNav = t.contains("navighează") || t.contains("navigheaza") ||
                    t.contains("recalculeaz") || t.contains("ieșirea") || t.contains("iesirea") ||
                    t.contains("se caută curse") || t.contains("se cauta curse")
        if (isNav && !hasAccept) return false
        return hasAccept || (hasTriple && t.length < 800)
    }

    private fun isConfirmTarifScreen(raw: String): Boolean {
        val hasConfirm = raw.contains("confirmă tariful") || raw.contains("confirma tariful") ||
                         raw.contains("confirmă tarif") || raw.contains("confirma tarif")
        val hasComp = raw.contains("cursă cu compensare") || raw.contains("cursa cu compensare") ||
                      raw.contains("colectează numerar") || raw.contains("colecteaza numerar") ||
                      raw.contains("bolt adaugă") || raw.contains("bolt adauga")
        return hasConfirm && (hasComp || raw.contains("total"))
    }

    private fun parseConfirmTarifAmounts(raw: String) {
        REGEX_TOTAL_TARIF.find(raw)?.let { m ->
            m.groupValues[1].replace(',', '.').toFloatOrNull()?.let {
                if (it > 0f && it < 5000f) pendingConfirmTotal = it
            }
        }
        REGEX_COLECTEAZA.find(raw)?.let { m ->
            val g = m.groupValues.drop(1).firstOrNull { it.isNotBlank() } ?: ""
            g.replace(',', '.').toFloatOrNull()?.let {
                if (it > 0f && it < 5000f) pendingConfirmCash = it
            }
        }
        REGEX_BOLT_ADAUGA.find(raw)?.let { m ->
            val g = m.groupValues.drop(1).firstOrNull { it.isNotBlank() } ?: ""
            g.replace(',', '.').toFloatOrNull()?.let {
                if (it > 0f && it < 5000f) pendingConfirmAdds = it
            }
        }
        if (pendingConfirmTotal <= 0f && pendingConfirmCash > 0f && pendingConfirmAdds > 0f) {
            pendingConfirmTotal = pendingConfirmCash + pendingConfirmAdds
        }
        if (pendingConfirmCash <= 0f && pendingConfirmTotal > 0f && pendingConfirmAdds > 0f) {
            pendingConfirmCash = pendingConfirmTotal - pendingConfirmAdds
        }
    }

    private fun finalizeCompensatedOrConfirmRide(raw: String?) {
        try {
            var total = pendingConfirmTotal
            var cash = pendingConfirmCash
            var adds = pendingConfirmAdds

            if (raw != null) {
                if (total <= 0f) {
                    REGEX_TOTAL_TARIF.find(raw)?.let { m ->
                        m.groupValues[1].replace(',', '.').toFloatOrNull()?.let { if (it > 0f && it < 5000f) total = it }
                    }
                }
                if (cash <= 0f) {
                    REGEX_COLECTEAZA.find(raw)?.let { m ->
                        val g = m.groupValues.drop(1).firstOrNull { it.isNotBlank() } ?: ""
                        g.replace(',', '.').toFloatOrNull()?.let { if (it > 0f && it < 5000f) cash = it }
                    }
                }
                if (adds <= 0f) {
                    REGEX_BOLT_ADAUGA.find(raw)?.let { m ->
                        val g = m.groupValues.drop(1).firstOrNull { it.isNotBlank() } ?: ""
                        g.replace(',', '.').toFloatOrNull()?.let { if (it > 0f && it < 5000f) adds = it }
                    }
                }
            }

            if (total <= 0f && cash > 0f && adds > 0f) total = cash + adds
            if (total <= 0f && cash > 0f) total = cash

            // Match by price dacă sunt mai multe IN_PROGRESS
            val target = Trips.matchInProgress(this, if (total > 0f) total else null) ?: return
            if (total <= 0f) total = target.price
            if (total <= 0f) { resetCompletionState(); return }

            val com: Float = when {
                adds > 0f -> -adds
                cash > 0f && total > cash -> cash - total
                else -> {
                    val comRate = getSharedPreferences("cfg", MODE_PRIVATE).getFloat("commission", 20f)
                    if (comRate > 0f && comRate < 100f) total * comRate / (100f - comRate) else 0f
                }
            }

            Trips.updateStatus(this, target.ts, Trips.ST_COMPLETED)
            Trips.updatePrice(this, target.ts, total)
            Trips.updateCom(this, target.ts, com)
            Trips.updatePaymentType(this, target.ts, "cash")

            log("CONFIRMED COMPENSATED: ts=${target.ts} total=%.2f cash=%.2f adds=%.2f com=%.2f".format(total, cash, adds, com))
            handler.post {
                Toast.makeText(this@OfferReader, "Finalizată: %.2f lei".format(total), Toast.LENGTH_SHORT).show()
            }
        } catch (e: Throwable) {
            log("FINALIZE ERR: ${e.message?.take(60)}")
        }
        resetCompletionState()
        val next = Trips.firstInProgress(this)
        if (next != null) {
            awaitingCompletion = true
            lastSavedTs = next.ts
            lastOfferPrice = next.price
            lastPaymentType = next.paymentType
        }
    }

    private fun handleClick(event: AccessibilityEvent, platform: String, now: Long) {
        val text = buildString {
            event.text?.forEach { append(it).append(' ') }
            event.source?.text?.let { append(it).append(' ') }
            event.source?.contentDescription?.let { append(it).append(' ') }
        }.replace(Regex("\\s+"), " ").lowercase()

        val isAccept = text.contains("accept") || text.contains("confirm") ||
                       text.contains("selecteaz") || text.contains("ia cursa")
        val isFinalize = text.contains("finalizează") || text.contains("finalizeaza") ||
                         text.contains("încheie") || text.contains("incheie") ||
                         text.contains("termină cursa") || text.contains("termina cursa") ||
                         text.contains("end trip") || text.contains("finish trip") ||
                         text.contains("complete ride")
        val isCashCollect = text.contains("încasează") || text.contains("incaseaza") ||
                            text.contains("collect cash")

        val o = pendingOffer
        if (isAccept && now - pendingAt < STALE_PENDING_MS) {
            val offerToSave = o ?: run {
                if (lastOfferScreenText.isNotEmpty()) {
                    OfferParser.parse(lastOfferScreenText, avgSpeed())
                } else null
            }
            if (offerToSave != null) {
                log("ACCEPT CLICK $platform: ${offerToSave.priceRon}")
                saveTrip(offerToSave, now)
                lastSavedTs = now
                lastOfferPrice = offerToSave.priceRon
                lastPaymentType = offerToSave.paymentType
                awaitingCompletion = true
                finishClickedAt = 0L
                pendingCashGross = 0f
                arrivalDetectedAt = 0L
                awaitingConfirmSwipe = false
                pendingOffer = null
                lastOfferKey = ""
                lastOfferScreenText = ""

                handler.removeCallbacks(completionTimeout)
                handler.postDelayed(completionTimeout, COMPLETION_TIMEOUT)
                handler.post {
                    Toast.makeText(this@OfferReader, "Cursă pornită", Toast.LENGTH_SHORT).show()
                }
                return
            }
        }

        if (isFinalize && awaitingCompletion && lastSavedTs > 0) {
            finishClickedAt = now
            log("FINISH CLICK $platform: $lastOfferPrice")
            return
        }

        if (isCashCollect) {
            val grossMatch = REGEX_ANY_RON.find(text)
            if (grossMatch != null) {
                val g = grossMatch.groupValues[1].replace(',', '.').toFloatOrNull() ?: 0f
                if (g > 0f) pendingCashGross = g
                log("CASH COLLECT: gross=$pendingCashGross")
            }
            if (!awaitingCompletion) {
                val oldest = Trips.firstInProgress(this)
                if (oldest != null) {
                    awaitingCompletion = true
                    lastSavedTs = oldest.ts
                    lastOfferPrice = oldest.price
                    lastPaymentType = oldest.paymentType
                }
            }
            if (finishClickedAt == 0L) finishClickedAt = now
            return
        }
    }

    private fun saveTrip(o: OfferParser.Offer, now: Long) {
        try {
            val r = Calc.compute(this, o)
            val trip = Trips.Trip(
                0, now, o.priceRon, o.pickupKm, o.tripKm,
                r.grossPerKm, r.totalMin.toFloat(), r.expPersonal, r.netProfit,
                r.commission, r.fuelCost, r.wearCost,
                o.platform, pendingAt,
                o.paymentType, Trips.ST_IN_PROGRESS, o.priceRon,
                o.routeFrom, o.routeTo, o.isPriority
            )
            Trips.append(this, trip)
            log("SAVED IN_PROGRESS: ${o.priceRon} RON [${o.platform}]")
        } catch (e: Throwable) {
            log("SAVE ERR: ${e.message?.take(60)}")
        }
    }

    private fun handleOffer(offer: OfferParser.Offer, now: Long, platform: String) {
        val key = "${offer.priceRon}|${offer.pickupKm}|${offer.tripKm}"
        if (key == lastOfferKey && now - lastOfferAt < REOFFER_MS) return

        pendingOffer?.let { old ->
            if (key != lastOfferKey) saveRejected(old)
        }

        lastOfferKey = key
        lastOfferAt = now
        pendingOffer = offer
        pendingAt = now

        val r = Calc.compute(this, offer)
        log("OFERTA: $key [$platform] ${r.label} (awaiting=$awaitingCompletion)")
        showOverlay(r)
        speak(r)
        vibrate(r.level)

        handler.postDelayed({
            if (pendingOffer === offer) {
                saveRejected(offer)
                pendingOffer = null
            }
        }, 40_000L)
    }

    private fun handleCompletion(raw: String, now: Long) {
        val parsedPrice = if (raw == "fallback") null else
            parseCompletionPrice(raw, lastOfferPrice, lastPaymentType, pendingCashGross)

        // Match by price dacă sunt mai multe IN_PROGRESS
        val target = Trips.matchInProgress(this, parsedPrice) ?: return
        val finalPrice = parsedPrice ?: target.price

        try {
            Trips.updateStatus(this, target.ts, Trips.ST_COMPLETED)
            if (Math.abs(finalPrice - target.price) > 0.01f) {
                Trips.updatePrice(this, target.ts, finalPrice)
                val finalCom = parseCompletionCom(raw)
                if (finalCom != null) {
                    Trips.updateCom(this, target.ts, finalCom)
                } else {
                    val comRate = getSharedPreferences("cfg", MODE_PRIVATE).getFloat("commission", 20f)
                    val newCom = if (comRate > 0f && comRate < 100f) finalPrice * comRate / (100f - comRate) else 0f
                    Trips.updateCom(this, target.ts, newCom)
                }
                log("COMPLETION: ts=${target.ts} %.2f -> %.2f".format(target.price, finalPrice))
            } else {
                val finalCom = parseCompletionCom(raw)
                if (finalCom != null) {
                    Trips.updateCom(this, target.ts, finalCom)
                }
                log("COMPLETION: ts=${target.ts} unchanged")
            }

            val detected = OfferParser.parse(raw, avgSpeed())?.paymentType ?: ""
            if (detected.isNotEmpty() && detected != "unknown" && detected != target.paymentType) {
                Trips.updatePaymentType(this, target.ts, detected)
            }

            notificationManagerCancel()

            handler.post {
                Toast.makeText(this@OfferReader, "Finalizată: %.2f lei".format(finalPrice), Toast.LENGTH_SHORT).show()
            }
        } catch (e: Throwable) {
            log("COMPLETION ERR: ${e.message?.take(60)}")
        }

        resetCompletionState()
        val next = Trips.firstInProgress(this)
        if (next != null) {
            awaitingCompletion = true
            lastSavedTs = next.ts
            lastOfferPrice = next.price
            lastPaymentType = next.paymentType
            log("NEXT IN_PROGRESS: ts=${next.ts} price=${next.price}")
        }
    }

    private fun handleCancel(raw: String, now: Long) {
        val target = Trips.firstInProgress(this) ?: return
        val comp = parseCompensation(raw)
        try {
            if (comp != null && comp > 0f) {
                Trips.updateStatus(this, target.ts, Trips.ST_COMPLETED)
                Trips.updatePrice(this, target.ts, comp)
                Trips.updateCom(this, target.ts, 0f)
                log("CANCEL COMP: ${target.ts} %.2f".format(comp))
                handler.post {
                    Toast.makeText(this@OfferReader, "Anulată cu compensație: %.2f lei".format(comp), Toast.LENGTH_SHORT).show()
                }
            } else {
                Trips.updateStatus(this, target.ts, Trips.ST_CANCELLED)
                log("CANCEL: ${target.ts} %.2f".format(target.price))
                handler.post {
                    Toast.makeText(this@OfferReader, "Cursă anulată", Toast.LENGTH_SHORT).show()
                }
            }
        } catch (e: Throwable) {
            log("CANCEL ERR: ${e.message?.take(60)}")
        }
        resetCompletionState()
    }

    private fun isCompletionScreen(raw: String): Boolean {
        if (COMPLETION_MARKERS.any { raw.contains(it) }) return true
        if (REGEX_INCASAT.containsMatchIn(raw)) return true
        if (REGEX_PRIMESTI.containsMatchIn(raw) &&
            (raw.contains("comision") || raw.contains("încasat") || raw.contains("incasat"))) return true
        return false
    }

    private fun isCancelScreen(raw: String): Boolean =
        CANCEL_MARKERS.any { raw.contains(it) }

    private fun parseCompletionPrice(raw: String, offerPrice: Float, paymentType: String, pendingGross: Float): Float? {
        REGEX_RAMANE.find(raw)?.let { m ->
            m.groupValues[1].replace(',', '.').toFloatOrNull()?.let {
                if (it > 0f && it < 5000f) return it
            }
        }
        REGEX_PRIMESTI.find(raw)?.let { m ->
            m.groupValues[1].replace(',', '.').toFloatOrNull()?.let {
                if (it > 0f && it < 5000f) return it
            }
        }
        REGEX_INCASAT.find(raw)?.let { m ->
            m.groupValues[1].replace(',', '.').toFloatOrNull()?.let {
                if (it > 0f && it < 5000f) return it
            }
        }
        val grossMatch = REGEX_PLATESTE.find(raw)
        if (grossMatch != null) {
            val gross = grossMatch.groupValues[1].replace(',', '.').toFloatOrNull()
            if (gross != null && gross > 0f && gross < 5000f) {
                val com = parseCompletionCom(raw)
                if (com != null && com > 0f && com < gross) return gross - com
                val comRate = getSharedPreferences("cfg", MODE_PRIVATE).getFloat("commission", 20f)
                if (comRate > 0f && comRate < 100f) return gross * (100f - comRate) / 100f
            }
        }
        if (pendingGross > 0f && pendingGross < 5000f) {
            val comRate = getSharedPreferences("cfg", MODE_PRIVATE).getFloat("commission", 20f)
            if (comRate > 0f && comRate < 100f) return pendingGross * (100f - comRate) / 100f
            return pendingGross
        }
        if (offerPrice > 0f) return offerPrice
        return REGEX_ANY_RON.findAll(raw).mapNotNull { m ->
            m.groupValues[1].replace(',', '.').toFloatOrNull()?.takeIf { it in 3f..2000f }
        }.maxOrNull()
    }

    private fun parseCompletionCom(raw: String): Float? {
        REGEX_COM.find(raw)?.let { m ->
            return m.groupValues[1].replace(',', '.').toFloatOrNull()?.takeIf { it > 0f && it < 1000f }
        }
        return null
    }

    private fun parseCompensation(raw: String): Float? {
        REGEX_COMP.find(raw)?.let { m ->
            return m.groupValues[1].replace(',', '.').toFloatOrNull()?.takeIf { it in 0.5f..200f }
        }
        return null
    }

    private fun saveRejected(o: OfferParser.Offer) {
        try {
            val r = Calc.compute(this, o)
            val line = "${System.currentTimeMillis()},${o.priceRon},${o.pickupKm},${o.tripKm},${r.grossPerKm},${r.totalMin},${r.netProfit},${if (r.level == 2) 1 else 0},${o.platform}"
            openFileOutput("rejected.csv", MODE_APPEND).bufferedWriter().use { it.appendLine(line) }
            log("REFUZAT: ${o.priceRon} RON [${o.platform}]")
        } catch (_: Throwable) {}
    }

    private fun avgSpeed(): Float {
        val v = getSharedPreferences("cfg", MODE_PRIVATE).getFloat("avgSpeedKmh", 25f)
        return if (v >= 5f) v else 25f
    }

    private fun speak(r: Calc.Result) {
        val mode = getSharedPreferences("cfg", MODE_PRIVATE).getInt("ttsMode", 1)
        val ok = when (mode) { 1 -> true; 2 -> r.level == 2; 3 -> r.level == 0; else -> false }
        if (!ok) return
        try { tts?.speak(r.speech, TextToSpeech.QUEUE_FLUSH, null, "o") } catch (_: Throwable) {}
    }

    private fun vibrate(level: Int) {
        try {
            val v = vibrator ?: return
            val ms = when (level) { 2 -> 120L; 1 -> 250L; else -> 500L }
            if (Build.VERSION.SDK_INT >= 26) v.vibrate(VibrationEffect.createOneShot(ms, VibrationEffect.DEFAULT_AMPLITUDE))
            else @Suppress("DEPRECATION") v.vibrate(ms)
        } catch (_: Throwable) {}
    }

    private fun showOverlay(r: Calc.Result) {
        try {
            removeOverlay()
            val d = resources.displayMetrics.density
            fun dp(v: Int): Int = (v * d).toInt()
            val c = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                background = GradientDrawable().apply {
                    setColor(Color.parseColor("#F2000000"))
                    cornerRadius = 22f * d
                    setStroke(dp(5), r.color)
                }
                setPadding(dp(12), dp(10), dp(12), dp(10))
                setOnTouchListener(dragListener())
                elevation = 18f
            }

            val hr = LinearLayout(this).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
            }
            hr.addView(TextView(this).apply {
                text = "${r.platform} · ${r.label}"
                setTextColor(Color.BLACK)
                textSize = 16f
                typeface = Typeface.DEFAULT_BOLD
                gravity = Gravity.CENTER
                setPadding(dp(10), dp(4), dp(10), dp(4))
                background = GradientDrawable().apply {
                    setColor(r.color)
                    cornerRadius = 12f * d
                }
                layoutParams = LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f)
            })
            hr.addView(TextView(this).apply {
                text = "X"
                setTextColor(Color.parseColor("#AAAAAA"))
                textSize = 18f
                setPadding(dp(12), 0, dp(4), 0)
                setOnClickListener { removeOverlay() }
            })
            c.addView(hr)

            fun col(big: String, small: String): LinearLayout {
                val box = LinearLayout(this@OfferReader).apply {
                    orientation = LinearLayout.VERTICAL
                    gravity = Gravity.CENTER
                    layoutParams = LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f)
                }
                box.addView(TextView(this@OfferReader).apply {
                    text = big
                    setTextColor(r.color)
                    textSize = 34f
                    typeface = Typeface.DEFAULT_BOLD
                    gravity = Gravity.CENTER
                })
                box.addView(TextView(this@OfferReader).apply {
                    text = small
                    setTextColor(Color.parseColor("#BBBBBB"))
                    textSize = 11f
                    gravity = Gravity.CENTER
                })
                return box
            }
            val row = LinearLayout(this).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER
                setPadding(0, dp(8), 0, dp(4))
            }
            row.addView(col("%.2f".format(r.grossPerKm).replace('.', ','), "RON/km"))
            row.addView(col("%.0f".format(r.netProfit), "RĂMÂNE"))
            c.addView(row)

            val hour = if (r.grossPerHour > 0f) "RON/oră: %.0f  ·  ".format(r.grossPerHour) else ""
            c.addView(TextView(this).apply {
                text = hour + "%.1f km · %d min · %.2f RON".format(r.totalKm, r.totalMin, r.priceRon).replace('.', ',')
                setTextColor(Color.WHITE)
                textSize = 12f
                gravity = Gravity.CENTER
            })
            c.addView(TextView(this).apply {
                text = "Cheltuieli: %.0f RON".format(r.totalExpenses) + if (r.longPickup) "   ⚠ Preluare lungă" else ""
                setTextColor(Color.parseColor(if (r.longPickup) "#FFB74D" else "#AAAAAA"))
                textSize = 11f
                gravity = Gravity.CENTER
            })

            val t = if (Build.VERSION.SDK_INT >= 26) WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
                    else @Suppress("DEPRECATION") WindowManager.LayoutParams.TYPE_PHONE
            val p = WindowManager.LayoutParams(dp(320), WindowManager.LayoutParams.WRAP_CONTENT, t,
                WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE, PixelFormat.TRANSLUCENT)
            p.gravity = Gravity.TOP or Gravity.CENTER_HORIZONTAL
            p.y = dp(90)
            wm?.addView(c, p)
            overlay = c
            c.tag = p
            handler.postDelayed(autoDismiss, 25_000L)
        } catch (_: Throwable) {}
    }

    private fun dragListener(): View.OnTouchListener {
        var sx = 0; var sy = 0; var tx = 0f; var ty = 0f; var mv = false
        return View.OnTouchListener { v, e ->
            val p = v.tag as? WindowManager.LayoutParams ?: return@OnTouchListener false
            when (e.action) {
                MotionEvent.ACTION_DOWN -> { sx = p.x; sy = p.y; tx = e.rawX; ty = e.rawY; mv = false; true }
                MotionEvent.ACTION_MOVE -> {
                    val dx = (e.rawX - tx).toInt()
                    val dy = (e.rawY - ty).toInt()
                    if (dx * dx + dy * dy > 100) mv = true
                    if (mv) {
                        p.x = sx + dx; p.y = sy + dy
                        try { wm?.updateViewLayout(v, p) } catch (_: Exception) {}
                    }
                    true
                }
                MotionEvent.ACTION_UP -> { if (!mv) removeOverlay(); true }
                else -> false
            }
        }
    }

    private fun removeOverlay() {
        try {
            handler.removeCallbacks(autoDismiss)
            overlay?.let { try { wm?.removeView(it) } catch (_: Exception) {} }
            overlay = null
        } catch (_: Throwable) {}
    }

    override fun onInterrupt() {
        removeOverlay()
        removeSidePanel()
        removeSideBar()
    }

    override fun onDestroy() {
        instance = null
        removeOverlay()
        removeSidePanel()
        removeSideBar()
        handler.removeCallbacks(stuckAlertRunnable)
        try { unregisterReceiver(screenOff) } catch (_: Throwable) {}
        try { unregisterReceiver(notificationAction) } catch (_: Throwable) {}
        try { tts?.stop(); tts?.shutdown() } catch (_: Throwable) {}
        tts = null
        super.onDestroy()
    }
}
''')

# ========== FUEL ACTIVITY ==========
w('app/src/main/java/ro/profitride/FuelActivity.kt', r'''
package ro.profitride
import android.app.AlertDialog
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class FuelActivity : AppCompatActivity() {
    data class Fill(val ts: Long, val odo: Float, val liters: Float, val price: Float)
    private val df = SimpleDateFormat("dd.MM.yy", Locale.getDefault())

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        try {
            setContentView(R.layout.activity_fuel)
            findViewById<Button>(R.id.btnAddFuel).setOnClickListener { add() }
            findViewById<Button>(R.id.btnApplyFuel).setOnClickListener { apply() }
            findViewById<Button>(R.id.btnClearFuel).setOnClickListener {
                AlertDialog.Builder(this).setTitle("Șterge istoricul").setMessage("Ștergi toate alimentările?")
                    .setPositiveButton("Da") { _, _ -> deleteFile("fuel.csv"); refresh() }
                    .setNegativeButton("Nu", null).show()
            }
            refresh()
        } catch (e: Exception) { finish() }
    }

    private fun fills(): List<Fill> {
        val out = ArrayList<Fill>()
        try {
            openFileInput("fuel.csv").bufferedReader().useLines { ls ->
                ls.forEach { raw ->
                    val p = raw.trim().split(",")
                    if (p.size >= 4) {
                        val ts = p[0].toLongOrNull(); val o = p[1].toFloatOrNull()
                        val l = p[2].toFloatOrNull(); val pr = p[3].toFloatOrNull()
                        if (ts != null && o != null && l != null && pr != null) out.add(Fill(ts, o, l, pr))
                    }
                }
            }
        } catch (_: Exception) {}
        return out.sortedBy { it.odo }
    }

    private fun consumption(f: List<Fill>): Float? {
        if (f.size < 2) return null
        val km = f.last().odo - f.first().odo
        if (km <= 0f) return null
        val l = f.drop(1).sumOf { it.liters.toDouble() }.toFloat()
        return l / km * 100f
    }

    private fun num(id: Int): Float? = findViewById<EditText>(id).text.toString().replace(',', '.').toFloatOrNull()

    private fun add() {
        val odo = num(R.id.etOdo); val l = num(R.id.etLiters); val pr = num(R.id.etPriceL)
        if (odo == null || l == null || pr == null || odo <= 0f || l <= 0f || pr <= 0f) {
            Toast.makeText(this, "Completează toate câmpurile", Toast.LENGTH_SHORT).show(); return
        }
        try {
            openFileOutput("fuel.csv", MODE_APPEND).bufferedWriter().use { it.appendLine("${System.currentTimeMillis()},$odo,$l,$pr") }
            findViewById<EditText>(R.id.etOdo).setText("")
            findViewById<EditText>(R.id.etLiters).setText("")
            findViewById<EditText>(R.id.etPriceL).setText("")
            Toast.makeText(this, "Salvat", Toast.LENGTH_SHORT).show()
            refresh()
        } catch (_: Exception) {}
    }

    private fun apply() {
        val f = fills()
        val c = consumption(f)
        if (c == null) { Toast.makeText(this, "Ai nevoie de minim 2 alimentări", Toast.LENGTH_SHORT).show(); return }
        val last = f.maxByOrNull { it.ts } ?: return
        getSharedPreferences("cfg", MODE_PRIVATE).edit().putFloat("consumption", c).putFloat("fuelPrice", last.price).apply()
        Toast.makeText(this, "Aplicat: %.1f L/100km, %.2f RON/L".format(c, last.price), Toast.LENGTH_LONG).show()
    }

    private fun refresh() {
        val f = fills()
        val c = consumption(f)
        val totL = f.sumOf { it.liters.toDouble() }
        val avgP = if (totL > 0.0) (f.sumOf { (it.liters * it.price).toDouble() } / totL).toFloat() else 0f
        val sb = StringBuilder()
        sb.append("Alimentări: ${f.size}\n")
        if (c != null) {
            sb.append("Consum real: ${"%.2f".format(c)} L/100km\n")
            sb.append("Preț mediu: ${"%.2f".format(avgP)} RON/L\n")
            sb.append("Cost: ${"%.2f".format(c * avgP / 100f)} RON/km\n")
        } else {
            sb.append("Adaugă minim 2 alimentări pline\npentru a calcula consumul.\n")
        }
        if (f.isNotEmpty()) {
            sb.append("----------\nUltimele:\n")
            f.takeLast(5).reversed().forEach {
                sb.append("${df.format(Date(it.ts))}  ${"%.0f".format(it.odo)} km  ${"%.1f".format(it.liters)} L  ${"%.2f".format(it.price)}\n")
            }
        }
        findViewById<TextView>(R.id.tvFuelInfo).text = sb.toString().trimEnd()
    }
}
''')

# ========== VEHICLE ACTIVITY ==========
w('app/src/main/java/ro/profitride/VehicleActivity.kt', r'''
package ro.profitride
import android.app.DatePickerDialog
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import java.text.SimpleDateFormat
import java.util.Calendar
import java.util.Locale

class VehicleActivity : AppCompatActivity() {
    private lateinit var prefs: android.content.SharedPreferences
    private val df = SimpleDateFormat("dd.MM.yyyy", Locale.getDefault())

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        try {
            setContentView(R.layout.activity_vehicle)
            prefs = getSharedPreferences("vehicle", MODE_PRIVATE)
            val fields = listOf(
                "rca" to findViewById<EditText>(R.id.etRca),
                "rcaPers" to findViewById<EditText>(R.id.etRcaPers),
                "rcaBag" to findViewById<EditText>(R.id.etRcaBag),
                "itp" to findViewById<EditText>(R.id.etItp),
                "stingator" to findViewById<EditText>(R.id.etStingator),
                "trusa" to findViewById<EditText>(R.id.etTrusa),
                "copie" to findViewById<EditText>(R.id.etCopie),
                "ecusoane" to findViewById<EditText>(R.id.etEcusoane),
                "fisa" to findViewById<EditText>(R.id.etFisa)
            )
            for ((k, et) in fields) {
                val s = prefs.getLong(k, 0L)
                if (s > 0) et.setText(df.format(Calendar.getInstance().apply { timeInMillis = s }.time))
                et.setOnClickListener { showDp(k, et) }
            }
            findViewById<Button>(R.id.btnSaveVehicle).setOnClickListener {
                Toast.makeText(this, "Salvat!", Toast.LENGTH_SHORT).show()
                finish()
            }
            findViewById<Button>(R.id.btnResetVehicle).setOnClickListener {
                prefs.edit().clear().apply()
                fields.forEach { it.second.setText("") }
                Toast.makeText(this, "Resetat!", Toast.LENGTH_SHORT).show()
            }
        } catch (e: Exception) {
            Toast.makeText(this, "Eroare: ${e.message}", Toast.LENGTH_LONG).show()
            finish()
        }
    }

    private fun showDp(k: String, et: EditText) {
        val c = Calendar.getInstance()
        val cur = prefs.getLong(k, 0L)
        if (cur > 0) c.timeInMillis = cur
        DatePickerDialog(this, { _, y, m, d ->
            val nc = Calendar.getInstance().apply { set(y, m, d, 0, 0, 0) }
            prefs.edit().putLong(k, nc.timeInMillis).apply()
            et.setText(df.format(nc.time))
        }, c.get(Calendar.YEAR), c.get(Calendar.MONTH), c.get(Calendar.DAY_OF_MONTH)).apply {
            datePicker.minDate = System.currentTimeMillis() - 1000
            show()
        }
    }
}
''')

# ========== SETTINGS ACTIVITY (cu Export CSV) ==========
w('app/src/main/java/ro/profitride/SettingsActivity.kt', r'''
package ro.profitride
import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity

class SettingsActivity : AppCompatActivity() {
    private val fields = listOf(
        Triple("fuelPrice", R.id.etFuelPrice, 7.5f),
        Triple("consumption", R.id.etConsumption, 7f),
        Triple("commission", R.id.etCommission, 20f),
        Triple("extraCost", R.id.etExtraCost, 0.5f),
        Triple("fixedDaily", R.id.etFixedDaily, 0f),
        Triple("goalDaily", R.id.etGoal, 500f),
        Triple("goalHours", R.id.etGoalHours, 8f),
        Triple("minPerKm", R.id.etMinPerKm, 2.5f),
        Triple("minPerHour", R.id.etMinPerHour, 60f),
        Triple("longPickupKm", R.id.etLongPickup, 4f),
        Triple("minPerKmLong", R.id.etMinPerKmLong, 3f),
        Triple("avgSpeedKmh", R.id.etAvgSpeed, 25f)
    )

    private fun ttsName(m: Int) = when (m) {
        1 -> "Anunț vocal: toate ofertele"
        2 -> "Anunț vocal: doar profitabile"
        3 -> "Anunț vocal: doar neprofitabile"
        else -> "Anunț vocal: oprit"
    }
    private fun themeName(m: Int) = when (m) {
        1 -> "Temă: luminoasă"
        2 -> "Temă: întunecată"
        else -> "Temă: după sistem"
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        try {
            setContentView(R.layout.activity_settings)
            val p = getSharedPreferences("cfg", MODE_PRIVATE)
            for ((k, id, def) in fields) findViewById<EditText>(id).setText(p.getFloat(k, def).toString())

            val bt = findViewById<Button>(R.id.btnTts)
            bt.text = ttsName(p.getInt("ttsMode", 1))
            bt.setOnClickListener {
                val next = when (p.getInt("ttsMode", 1)) { 1 -> 2; 2 -> 3; 3 -> 0; else -> 1 }
                p.edit().putInt("ttsMode", next).apply()
                bt.text = ttsName(next)
            }
            val bh = findViewById<Button>(R.id.btnTheme)
            bh.text = themeName(p.getInt("themeMode", 0))
            bh.setOnClickListener {
                val next = (p.getInt("themeMode", 0) + 1) % 3
                p.edit().putInt("themeMode", next).apply()
                bh.text = themeName(next)
                App.applyTheme(this)
            }
            findViewById<Button>(R.id.btnExport)?.setOnClickListener { exportCsv() }
            findViewById<Button>(R.id.btnSave).setOnClickListener {
                val e = p.edit()
                for ((k, id, def) in fields) {
                    e.putFloat(k, findViewById<EditText>(id).text.toString().replace(',', '.').toFloatOrNull() ?: def)
                }
                e.apply()
                finish()
            }
        } catch (e: Exception) { finish() }
    }

    private fun exportCsv() {
        try {
            val offers = try { openFileInput("offers.csv").bufferedReader().use { it.readText() } } catch (_: Exception) { "" }
            if (offers.isBlank()) {
                Toast.makeText(this, "Nu există curse de exportat", Toast.LENGTH_SHORT).show()
                return
            }
            val header = "timestamp,tarif_net,km_preluare,km_cursa,lei_per_km,minute,cheltuieli,profit_net,comision,combustibil,uzura,platforma,offer_ts,tip_plata,status,offer_price,drum_de_la,drum_la,priority\n"
            val i = Intent(Intent.ACTION_SEND).apply {
                type = "text/plain"
                putExtra(Intent.EXTRA_SUBJECT, "ProfitRide - export curse")
                putExtra(Intent.EXTRA_TEXT, header + offers)
            }
            startActivity(Intent.createChooser(i, "Export curse"))
        } catch (e: Exception) {
            Toast.makeText(this, "Eroare export: ${e.message}", Toast.LENGTH_SHORT).show()
        }
    }
}
''')

# ========== EXPIRY WORKER ==========
w('app/src/main/java/ro/profitride/ExpiryWorker.kt', r'''
package ro.profitride
import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.Context
import android.os.Build
import androidx.core.app.NotificationCompat
import androidx.work.Worker
import androidx.work.WorkerParameters
import java.util.Calendar

class ExpiryWorker(context: Context, params: WorkerParameters) : Worker(context, params) {
    override fun doWork(): Result {
        try {
            val p = applicationContext.getSharedPreferences("vehicle", Context.MODE_PRIVATE)
            val items = mapOf(
                "rca" to "RCA", "rcaPers" to "RCA Persoane", "rcaBag" to "RCA Bagaje",
                "itp" to "ITP", "stingator" to "Stingător", "trusa" to "Trusă Medicală",
                "copie" to "Copie Conformă", "ecusoane" to "Ecusoane", "fisa" to "Fișă Medicală"
            )
            val today = Calendar.getInstance().apply {
                set(Calendar.HOUR_OF_DAY, 0); set(Calendar.MINUTE, 0)
                set(Calendar.SECOND, 0); set(Calendar.MILLISECOND, 0)
            }.timeInMillis
            for ((k, l) in items) {
                try {
                    val e = p.getLong(k, 0L)
                    if (e > 0) {
                        val d = Math.round((e - today) / 86_400_000.0)
                        if (d in longArrayOf(30L, 15L, 10L, 3L)) send(l, d.toInt())
                    }
                } catch (_: Exception) {}
            }
        } catch (_: Exception) {}
        return Result.success()
    }

    private fun send(l: String, d: Int) {
        try {
            val ch = "vehicle_alerts"
            val nm = applicationContext.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) nm.createNotificationChannel(
                NotificationChannel(ch, "Alerte", NotificationManager.IMPORTANCE_HIGH)
            )
            val n = NotificationCompat.Builder(applicationContext, ch)
                .setSmallIcon(android.R.drawable.ic_dialog_alert)
                .setContentTitle("Atenție! $l expiră curând!")
                .setContentText("Mai ai $d zile: $l.")
                .setPriority(NotificationCompat.PRIORITY_HIGH)
                .setAutoCancel(true)
                .build()
            nm.notify(l.hashCode(), n)
        } catch (_: Exception) {}
    }
}
''')
