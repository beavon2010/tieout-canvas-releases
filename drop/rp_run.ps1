param([string]$exe,[string]$tag)
$base='D:\TieOut Canvas test data\repro'
$w=Join-Path $env:LOCALAPPDATA 'com.tieoutcanvas.desktop'
$pq=(Get-ChildItem (Join-Path $w 'duckstage') -Filter *.parquet | Sort-Object Length -Descending | Select-Object -First 1).FullName.Replace('\','/')
$tmp=(Join-Path $base ('tmp_' + $tag)); New-Item -ItemType Directory -Force $tmp | Out-Null
$names=@('rp_join','rp_jcount','rp_sg','rp_sc'); $ps=@()
foreach($n in $names){
  $s=[IO.File]::ReadAllText((Join-Path $base ($n + '.sql')))
  $s=$s.Replace('__PQ__',$pq).Replace('__TMP__',$tmp.Replace('\','/'))
  $s=$s.Replace('__OUT__',($base + '/o_' + $tag + '.json').Replace('\','/')).Replace('__OUT2__',($base + '/o2_' + $tag + '.json').Replace('\','/')).Replace('__OUT3__',($base + '/o3_' + $tag + '.json').Replace('\','/'))
  $f=Join-Path $base ($tag + '_' + $n + '.sql'); [IO.File]::WriteAllText($f,$s)
  $ps += Start-Process -FilePath $exe -ArgumentList '-json','-bail',':memory:' -RedirectStandardInput $f -RedirectStandardOutput (Join-Path $base ($tag + '_' + $n + '.out')) -RedirectStandardError (Join-Path $base ($tag + '_' + $n + '.err')) -NoNewWindow -PassThru
}
$t0=Get-Date
foreach($p in $ps){ $p.WaitForExit() }
for($i=0;$i -lt 4;$i++){ $n=$names[$i]
  $e=Get-Content (Join-Path $base ($tag + '_' + $n + '.err')) -Raw -ErrorAction SilentlyContinue
  if($e){ $e=$e.Trim(); if($e.Length -gt 160){ $e=$e.Substring(0,160) } } else { $e='' }
  $tm=Select-String -Path (Join-Path $base ($tag + '_' + $n + '.out')) -Pattern 'Run Time' -ErrorAction SilentlyContinue | Select-Object -Last 1
  $tl=''; if($tm){ $tl=$tm.Line }
  $tag + ' ' + $n + ' exit=' + $p.ExitCode + ' code=' + $ps[$i].ExitCode + ' ' + $tl + ' err=' + $e }
'total secs=' + [math]::Round(((Get-Date)-$t0).TotalSeconds)
Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue
