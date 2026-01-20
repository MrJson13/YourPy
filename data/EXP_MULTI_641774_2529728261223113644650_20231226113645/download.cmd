:: Created on: 2023-12-26T13:04:03.17Z
@ECHO OFF
echo ------------ STARTING -------------
SET CurrentDir=%~dp0
SET ListFile="%CurrentDir%files.lst"
SET MultiMediaFile="%CurrentDir%MultiMediaFile"
SET ContainerName="data-dct"
::   ------------ Task 1 ---------------
SET AccountName="cdardctblobprodcn01"
SET AccountKey="sv=2018-03-28&ss=bfqt&srt=sco&sp=rwdlacup&se=2023-12-28T13:04:03Z&spr=https&sig=ha0K2fmSWFtt95xjQZopzU%%2BnM%%2FxkEYZs2VUA1NtA0%%2Bk%%3D"
SET EndpointSuffix="core.chinacloudapi.cn"
java -jar BlobDownloader.jar --storageAccountName %AccountName% --storageAccountKey %AccountKey% --endpointSuffix %EndpointSuffix% --containerName %ContainerName% --destinationFolder %MultiMediaFile% --fileList %ListFile%
echo ------------ COMPLETED ------------
PAUSE