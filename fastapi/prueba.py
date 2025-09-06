from fastapi import FastAPI
prueba = FastAPI()

@prueba.get("/")

async def root():
	return {"message:Hola Mundo"}