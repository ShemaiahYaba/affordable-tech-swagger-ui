from fastapi import FastAPI
from routers import user, products, cart

app = FastAPI(title="Affordable Tech API")

app.include_router(user.router, prefix="/user")
app.include_router(products.router, prefix="/products")
app.include_router(cart.router, prefix="/cart")
