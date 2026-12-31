$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
[void][Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
[void][Windows.Data.Pdf.PdfDocument,Windows.Data.Pdf,ContentType=WindowsRuntime]
[void][Windows.Storage.Streams.InMemoryRandomAccessStream,Windows.Storage.Streams,ContentType=WindowsRuntime]
$ms=[System.WindowsRuntimeSystemExtensions].GetMethods()
$asT=($ms|?{$_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'})[0]
$asA=($ms|?{$_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncAction'})[0]
function Wait-Op($o,$t){$k=$asT.MakeGenericMethod($t).Invoke($null,@($o));$k.Wait();$k.Result}
$f=Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync('D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Website product videos\_work\clip-check\shoot.pdf')) ([Windows.Storage.StorageFile])
$d=Wait-Op ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($f)) ([Windows.Data.Pdf.PdfDocument])
"pages $($d.PageCount)"
for($i=0;$i -lt $d.PageCount;$i++){
 $p=$d.GetPage($i);$s=New-Object Windows.Storage.Streams.InMemoryRandomAccessStream
 $o=New-Object Windows.Data.Pdf.PdfPageRenderOptions;$o.DestinationWidth=1500
 $asA.Invoke($null,@($p.RenderToStreamAsync($s,$o))).Wait()
 $n=[System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($s.GetInputStreamAt(0))
 $w=[IO.File]::Create(('D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Website product videos\_work\clip-check\sh_{0:d2}.png' -f ($i+1)));$n.CopyTo($w);$w.Close();$p.Dispose()
}
