/* Candidate registry, not installed or qualified inventory. All live execution disabled. */
const arsenalRows=[
 ['TL-001','jq','Linux · обработка','CLI','LOCAL','JSON: фильтрация и нормализация','Файл JSON → JSON','https://jqlang.org/manual/'],
 ['TL-002','ripgrep','Linux · обработка','CLI','LOCAL','Локальный поиск в коллекции','Текст → совпадения','https://github.com/BurntSushi/ripgrep'],
 ['TL-003','file','Linux · обработка','CLI','LOCAL','Определение типа файла','Файл → тип','https://man7.org/linux/man-pages/man1/file.1.html'],
 ['TL-004','sha256sum','Linux · обработка','CLI','LOCAL','Контроль целостности артефакта','Файл → SHA-256','https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html'],
 ['TL-005','ExifTool','Linux · медиа','CLI','LOCAL','Метаданные разрешённых файлов; фильтрация личных полей','Файл → метаданные','https://exiftool.org/'],
 ['TL-006','pdftotext / pdfinfo','Linux · медиа','CLI','LOCAL','Текст и свойства PDF','PDF → текст и свойства','https://poppler.freedesktop.org/'],
 ['TL-007','Tesseract','Linux · медиа','CLI','LOCAL','OCR разрешённых документов','Изображение → текст','https://tesseract-ocr.github.io/'],
 ['TL-008','FFprobe','Linux · медиа','CLI','LOCAL','Характеристики разрешённых аудио/видео','Файл → метаданные','https://ffmpeg.org/ffprobe.html'],
 ['TL-009','dig','Linux · инфраструктура','CLI','PUBLIC','Обычные DNS-запросы для согласованных доменов','Домен → DNS-записи','https://bind9.readthedocs.io/en/latest/manpages.html'],
 ['TL-010','WHOIS','Linux · инфраструктура','CLI','PUBLIC','Регистрационная информация в разрешённых пределах; предпочтителен RDAP','Домен → регистрационные данные','https://www.icann.org/rdap/'],
 ['TL-011','curl','Linux · инфраструктура','CLI','PUBLIC','Получение разрешённого публичного ресурса через контролируемый шлюз','URL → ответ','https://curl.se/docs/'],
 ['TL-012','OpenSSL','Linux · инфраструктура','CLI','LOCAL','Проверка локальных сертификатов и хешей','Сертификат → свойства','https://docs.openssl.org/'],
 ['TL-013','RDAP','Домены и инфраструктура','API','PUBLIC','Регистрационные данные доменов, минимизация полей','Домен → JSON','https://www.icann.org/rdap/'],
 ['TL-014','Censys','Домены и инфраструктура','API','PUBLIC','Сведения об авторизованной внешней поверхности','Разрешённый актив → наблюдения','https://docs.censys.com/reference/get-started'],
 ['TL-015','Shodan','Домены и инфраструктура','API','PUBLIC','Индекс публично наблюдаемых сервисов для разрешённых активов','Разрешённый актив → наблюдения','https://developer.shodan.io/api'],
 ['TL-016','SecurityTrails','Домены и инфраструктура','API','PUBLIC','Данные доменной инфраструктуры по разрешённому объёму','Домен → наблюдения','https://docs.securitytrails.com/'],
 ['TL-017','Wayback Machine','Веб и архивы','API','PUBLIC','Проверка исторических публичных страниц с учётом условий доступа','URL → архивный указатель','https://archive.org/help/wayback_api.php'],
 ['TL-018','GitHub REST API','Веб и архивы','API','PUBLIC','Репозитории, релизы и документация в разрешённом доступе','Репозиторий → метаданные','https://docs.github.com/en/rest'],
 ['TL-019','Crossref','Наука и патенты','API','PUBLIC','Библиографические метаданные и идентификаторы','Запрос → публикации','https://www.crossref.org/documentation/retrieve-metadata/rest-api/'],
 ['TL-020','OpenAlex','Наука и патенты','API','PUBLIC','Научные публикации и библиография','Запрос → публикации','https://docs.openalex.org/'],
 ['TL-021','arXiv API','Наука и патенты','API','PUBLIC','Поиск препринтов по теме','Запрос → публикации','https://info.arxiv.org/help/api/'],
 ['TL-022','Europe PMC','Наука и патенты','API','PUBLIC','Библиографический поиск биомедицинских работ','Запрос → публикации','https://europepmc.org/RestfulWebService'],
 ['TL-023','WIPO PATENTSCOPE','Наука и патенты','MANUAL','PUBLIC','Патентный поиск; автоматизация после проверки доступа','Запрос → ссылки','https://patentscope.wipo.int/'],
 ['TL-024','Google Trends','Рынок и медиа','MANUAL','PUBLIC','Относительный поисковый интерес, разрешённые выгрузки','Тема → временной ряд','https://support.google.com/trends/answer/4365533'],
 ['TL-025','YouTube Data API','Рынок и медиа','API','PUBLIC','Разрешённые публичные метаданные; отдельная политика производных метрик','Запрос → метаданные','https://developers.google.com/youtube/data/reference/rest/v3/videos/list'],
 ['TL-026','ЕГРЮЛ / ФНС','Реестры и закупки','MANUAL','PUBLIC','Публичные корпоративные сведения; автоматизация только при допустимых условиях','Организация → документы','https://egrul.nalog.ru/'],
 ['TL-027','ЕИС закупки','Реестры и закупки','MANUAL','PUBLIC','Опубликованные закупки и договоры; проверить доступ','Предмет → карточки','https://zakupki.gov.ru/'],
 ['TL-028','Maltego','Граф и фреймворки','EXTERNAL','REVIEW','Граф и трансформации; проверка конкретной интеграции','Сущности → граф','https://docs.maltego.com/support/solutions/articles/15000034021-local-transforms'],
 ['TL-029','Gephi','Граф и фреймворки','EXTERNAL','LOCAL','Визуализация локального обезличенного графа','Граф → визуализация','https://gephi.org/'],
 ['TL-030','SpiderFoot','Граф и фреймворки','CLI','REVIEW','Только утверждённые модули и разрешённые активы, инвентаризация модулей','Разрешённая сущность → наблюдения','https://github.com/smicallef/spiderfoot'],
 ['TL-031','Recon-ng','Граф и фреймворки','CLI','REVIEW','Избирательная квалификация модулей Marketplace','Разрешённая задача → наблюдения','https://github.com/lanmaster53/recon-ng-marketplace'],
 ['TL-032','theHarvester','Граф и фреймворки','CLI','REVIEW','Квалификация ограниченных модулей для собственных доменов, без личных контактов','Разрешённый домен → наблюдения','https://github.com/laramies/theHarvester'],
 ['TL-033','Nmap','Linux · полигон','CLI','LAB','Только авторизованный изолированный учебный полигон; не стандартный поиск','Лабораторный актив → отчёт','https://nmap.org/book/man.html'],
 ['TL-034','Wireshark / TShark','Linux · полигон','CLI','LOCAL','Анализ предоставленных правомерных захватов трафика, офлайн','PCAP → события','https://www.wireshark.org/docs/'],
 ['TL-035','Brave Search API','Веб и архивы','API','PUBLIC','Поисковый индекс веба, новостей и контекста для агентов; выбор разрешённого тарифного интерфейса','Тема → ссылки и метаданные','https://api-dashboard.search.brave.com/documentation']
];
const arsenalRuntimes=[
 ['ubuntu','Ubuntu / локальный worker','Основная кандидатная среда'],
 ['wsl','WSL2 / Ubuntu','Разработка на Windows, требуются проверки границы хоста'],
 ['kali','Kali Linux / изолированная VM','Учебный полигон, активные операции только внутри согласованного контура'],
 ['remote','Выделенный Linux worker','Корпоративный вариант, защищённый канал и отдельная авторизация']
];
const arsenalModes={LOCAL:'Локальный / офлайн',PUBLIC:'Разрешённый источник',REVIEW:'По отдельному допуску',LAB:'Только полигон'};
if(typeof module!=='undefined')module.exports={arsenalRows,arsenalRuntimes,arsenalModes};
