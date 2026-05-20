$env:JAVA_HOME = "C:\Program Files\Eclipse Adoptium\jre-11.0.30.7-hotspot"
$env:PATH = "$env:JAVA_HOME\bin;$env:PATH"

Set-Location "c:\Users\张阳扬\Desktop\QAMedicalKG\runtime\neo4j-community-4.4.31\bin"

$proc = Start-Process `
    -FilePath "c:\Users\张阳扬\Desktop\QAMedicalKG\runtime\neo4j-community-4.4.31\bin\neo4j.bat" `
    -ArgumentList "console" `
    -NoNewWindow `
    -PassThru

Write-Host "Neo4j process started, PID:" $proc.Id
