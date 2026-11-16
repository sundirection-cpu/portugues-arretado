#!/bin/bash
set -e
export JAVA_HOME=~/Android/jdk-17.0.21+9; export PATH=$JAVA_HOME/bin:$PATH
KSP=$(cat .keystore-pass)
BT=~/Android/sdk/build-tools/34.0.0; JAR=~/Android/sdk/platforms/android-34/android.jar
rm -rf build && mkdir -p build/res build/gen build/classes build/dex
$BT/aapt2 compile --dir app/res -o build/res/
$BT/aapt2 link -I $JAR --manifest app/AndroidManifest.xml -A app/assets --java build/gen -o build/base.apk build/res/*.flat --auto-add-overlay
javac --release 11 -classpath $JAR -d build/classes $(find app/src build/gen -name '*.java') 2>&1 | grep -v '^warning\|^Note' || true
$BT/d8 --release --lib $JAR --min-api 24 --output build/dex $(find build/classes -name '*.class')
cp build/base.apk build/unsigned.apk && (cd build/dex && zip -q ../unsigned.apk classes.dex)
$BT/zipalign -f -p 4 build/unsigned.apk build/aligned.apk
[ -f release.keystore ] || keytool -genkeypair -keystore release.keystore -alias arretado -keyalg RSA -keysize 2048 -validity 10000 -storepass $KSP -keypass $KSP -dname "CN=Portugues Arretado" >/dev/null 2>&1
$BT/apksigner sign --ks release.keystore --ks-pass pass:$KSP --key-pass pass:$KSP --out PortuguesArretado.apk build/aligned.apk
$BT/apksigner verify PortuguesArretado.apk && ls -la PortuguesArretado.apk
