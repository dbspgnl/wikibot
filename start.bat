# 이미지 빌드
docker build -t wikibot-app .

# 실행 (DB 영구 보존 및 포트 포워딩을 위한 설정 포함)
docker run -d \
  --name my-wikibot \
  -p 38080:38080 \
  -v /path/to/your/nas/db:/app/db \
  wikibot-app