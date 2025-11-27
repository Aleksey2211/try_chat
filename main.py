from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn
from timecheck import watch


check_app = FastAPI()

check_app.mount("/static", StaticFiles(directory="static"), name="static")


@check_app.get('/')
async def show_page() -> dict:
    time_now  = watch
    return {'massege' : "hello kitty",
            'time_now' : time_now,
            'image_url': "http://127.0.0.1:8000/static/imagetwo.jpg",
            'text_url': "http://127.0.0.1:8000/static/index.html"
    }
@check_app.get('/see')
async def show_new() -> dict:
    return {'massege' : "slowpotch"
    }


if __name__ == "__main__":
    uvicorn.run("main:check_app", port=8000)


