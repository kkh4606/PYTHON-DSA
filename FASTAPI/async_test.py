from fastapi import  FastAPI
import time

app = FastAPI()




@app.post('/test')
async def test():
    print('Hello World')
    time.sleep(5)
    print('Done')
    
    

if __name__ == "__main__":
    import  uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)