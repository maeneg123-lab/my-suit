from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import JSONResponse

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

port = [{"name" : "Интернет-магазин DriveStyle", "code" : ['Python', ' HTML', ' CSS', ' Sqlite', 'Cdek API', ' Cookies'], "url" : "/static/images/интернет магазин.png", "opis" : "Полноценный демонстрационный интернет-магазин авто-мерча: каталог с фильтрами, корзина, оформление заказа и автоматический расчёт доставки через API СДЭК. Управление товарами через админ-панель."},
        {"name" : "Платформа для стажеров", "code" : ['Python', ' HTML', ' CSS', ' Sqlite', ' Cookies'], "url" : "/static/images/для стажеров.png", "opis" : "Веб-платформа, где стажёры создают портфолио, а компании выбирают кандидатов. Реализованы регистрация, авторизация, личные кабинеты и встроенные чаты."},
        {"name" : "Сайт для Екатерины (бизнес-стратег)", "code" : ['Python', ' HTML', ' CSS'], "url" : "/static/images/стратег.png", "opis" : "Сайт-визитка для эксперта-практика: блоки «Кто я», «Ценности», «Продукты», «Кейсы» и удобная админ-панель для самостоятельного редактирования контента."},
        {"name" : "Бот для УК (модерация чата)", "code" : ['Python', ' Max API'], "url" : "/static/images/бот ук.png", "opis" : "MAX-бот для управляющей компании: автоматически удаляет оскорбления и спам в чатах, отправляет уведомления администратору. Работает 24/7 на VPS."},
        {"name" : "Система учёта для склада", "code" : ['Python', ' HTML', ' CSS', ' postgreSQL', "Golang"], "url" : "/static/images/мир жалюзи.png", "opis" : "Система управления складом для компании «Мир жалюзи»: учёт остатков. Реализованы автоматическое списание, поиск, фильтрация и админ-панель."},
        {"name" : "Мини-CRM для фрилансеров (бот)", "code" : ['Python', ' Sqlite', ' Telegram API'], "url" : "/static/images/2e58a507-b657-47d2-9ccb-e635f34d897b.jpg", "opis" : "Telegram-бот для учёта клиентов и заказов: база клиентов, статистика выручки, напоминания о долгах и недоделанных заказах. Помогает фрилансерам не терять деньги."},
        {"name" : "Бот для салона красоты", "code" : ['Python', ' Sqlite', 'Telegram API'], "url" : "/static/images/салон.jpg", "opis" : "Telegram-бот для записи клиентов в салон красоты: выбор услуги, удобное время, автоматические напоминания и сбор отзывов. Снижает нагрузку на администратора."}]

port2 = [{"url_sit" : "https://internet-shop-fenv.onrender.com/","name" : "Интернет-магазин DriveStyle", "func": ["• ✅ регистрация, вход", "• ✅ добавление товаров в корзину", "• ✅ оформление заказа с доставкой СДЭК, используется CDEK API "], "url_git" : "https://github.com/maeneg123-lab/internet_shop", "url_pic":['/static/images/shop_int/1.png', '/static/images/shop_int/2.png', '/static/images/shop_int/3.png', '/static/images/shop_int/4.png', '/static/images/shop_int/5.png', '/static/images/shop_int/6.png', '/static/images/shop_int/7.png', '/static/images/shop_int/8.png', '/static/images/shop_int/9.png']},
         {"url_sit" : "https://for-std.onrender.com/","name" : "Платформа для стажеров", "func": ["• ✅ регистрация, вход - как стажер или работодатель", "• ✅ просмотр отдельных пользователей и их портфолио", "•✅  чат с выбранным пользователем", "• ✅ список чатов пользователя", "• ✅ избранное"], "url_git" : "https://github.com/maeneg123-lab/for_std", "url_pic":['/static/images/std/1.png', '/static/images/std/2.png', '/static/images/std/3.png', '/static/images/std/4.png', '/static/images/std/5.png']},
         {"url_sit" : "","name" : "Сайт для Екатерины (бизнес-стратег)", "func": ["• ✅ главная страница", "• ✅ страница обо мне", "• ✅ Админ панель для работы на сайте и обработки заявок"], "url_git" : "", "url_pic":[]},
         {"url_sit" : "https://max.ru/id6229018513_bot","name" : "Бот для УК (модерация чата)", "func": ["• ✅ просматривает сообщения в группе и удаляет если они содержать неприемлемый контент"], "url_git" : "https://github.com/mir-j-ru/bot_max_uk", "url_pic":['/static/images/uk/1.png']},
         {"url_sit" : "-","name" : "Система учёта для склада", "func": ["• ✅ добавление/удаление комплектации на складе", "• ✅ обновление количества", "• ✅ вычет по изделию", "•  ✅ поиск по складу "], "url_git" : "https://github.com/mir-j-ru/mir-j-site", "url_pic":['/static/images/clad/мир жалюзи.png']},
         {"url_sit" : "-","name" : "Мини-CRM для фрилансеров (бот)", "func": ["• ✅ создание заказов, клиентов", "• ✅ подчет выручки", "• ✅ статистика по клиентам и заказам"], "url_git" : "https://github.com/bsbss794/crm_bot", "url_pic":[]},
         {"url_sit" : "-","name" : "Бот для салона красоты", "func": ["• ✅ добавление времени записи(админ)", "• ✅ напоминание о записи", "• ✅ просмотр клиентов(админ)", "• ✅ просмотр записей(админ)", "• ✅ просмотр записей(админ)", "• ✅ запись на прием", "• ✅ просмотр услуг", "• ✅ напоминание о записи", "• ✅ просмотр записей"], "url_git" : "https://github.com/maeneg123-lab/telegram-biautiful", "url_pic":[]}]

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="main.html", context={"port": port})

@app.get("/project/{name}", response_class=HTMLResponse)
async def read_root(request: Request, name: str):
    for i in port2:
        for j in port:
            if i["name"] == name and j["name"] == name:
                return templates.TemplateResponse(request=request, name="project.html", context={"port": j, "port2": i})
