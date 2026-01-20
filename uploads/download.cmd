@ECHO OFF
SET CurrentDir=%~dp0
SET ListFile="%CurrentDir%files.lst"
SET MultiMediaFile="%CurrentDir%MultiMediaFile"
SET AccountName="cdardctblobprodcn01"
SET AccountKey="sv=2018-03-28&ss=bfqt&srt=sco&sp=rwdlacup&se=2025-05-10T01:32:03Z&spr=https&sig=s1d42TuCJK1uuQqLG1r%%2Fdx%%2F1b3kHAfpujJt4k31R6n8%%3D"
SET EndpointSuffix="core.chinacloudapi.cn"
SET ContainerName="data-dct"
echo
echo *****CurrentDir:%CurrentDir%
echo *******ListFile:%ListFile%
echo *MultiMediaFile:%MultiMediaFile%
echo ****AccountName:%AccountName%
echo *****AccountKey:%AccountKey%
echo *****EndpointSuffix:%EndpointSuffix%
echo **ContainerName:%ContainerName%
echo **Starting Download****************************************************
java -jar BlobDownloader.jar --storageAccountName %AccountName% --storageAccountKey %AccountKey% --endpointSuffix %EndpointSuffix% --containerName %ContainerName% --destinationFolder %MultiMediaFile% --fileList %ListFile%
echo **Download entire files************************************************
