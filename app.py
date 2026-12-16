from fastapi import FastAPI
app=FastAPI(title='ALL-FILES')
@app.get('/api/health')
def h(): return {'status':'ok','node':'ALL-FILES'}
