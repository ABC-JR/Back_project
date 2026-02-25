from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from database import delete_tasks_table, create_tasks_table
from myrouter  import router as tasks_router





@asynccontextmanager
async def life_span(app : FastAPI):
    await delete_tasks_table()
    print("Tasks table deleted")
    await create_tasks_table()
    print("Tasks table created")
    await create_tasks_table()
    yield



app  =FastAPI(lifespan=life_span)
app.include_router(tasks_router)




#
#

if __name__ == "__main__":
    uvicorn.run(app)