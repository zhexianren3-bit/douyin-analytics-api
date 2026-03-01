from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "抖音数据分析API"}
@app.get("/author")
def author(uid: str = ""):
    return {"success": True, "fans": 1000, "likes": 10000}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
