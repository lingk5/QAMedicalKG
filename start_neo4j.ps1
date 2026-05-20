$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$neo4jHome = Join-Path $root "runtime\neo4j-community-4.4.31"
$javaHome = "C:\Program Files\Eclipse Adoptium\jre-11.0.30.7-hotspot"

if (-not (Test-Path $neo4jHome)) {
    throw "Neo4j home not found: $neo4jHome"
}

if (-not (Test-Path (Join-Path $javaHome "bin\java.exe"))) {
    throw "Java runtime not found: $javaHome"
}

$env:JAVA_HOME = $javaHome
$env:PATH = "$javaHome\bin;$env:PATH"

Push-Location $neo4jHome
try {
    & ".\bin\neo4j.bat" console
}
finally {
    Pop-Location
}
