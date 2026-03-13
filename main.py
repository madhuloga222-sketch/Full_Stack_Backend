from fastapi import FastAPI
from db.database import engine, Base
from models import farmer, vendor, order, order_items , inquiry , analytics , cart , product ,earning , review
from fastapi.middleware.cors import CORSMiddleware

from routers.farmer import router as farmer_router
from routers.vendor import router as vendor_router
from routers.product import router as product_router
from routers.order import router as order_router
from routers.order_items import router as order_items_router
from routers.inquiry import router as inquiry_router
from routers.analytics import router as analytics_router
from routers.cart import router as cart_router
from routers.earning import router as earning_router
from routers.review import router as review_router

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Backend is running"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods =["*"],
    allow_headers = ["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(farmer_router, prefix="/farmers", tags=["Farmers"])
app.include_router(product_router, prefix="/products", tags=["Products"])
app.include_router(order_router, prefix="/orders", tags=["Orders"])
app.include_router(vendor_router, prefix="/vendors", tags=["Vendors"])
app.include_router(order_items_router, prefix="/items", tags=["Order Items"])
app.include_router(inquiry_router, prefix="/inquiries", tags=["Inquiries"])
app.include_router(analytics_router, prefix="/analytics", tags=["Analytics"])
app.include_router(cart_router, prefix="/cart", tags=["Cart"])
app.include_router(earning_router, prefix="/earning", tags=["Earnings"])
app.include_router(review_router, prefix="/review", tags=["Reviews"])