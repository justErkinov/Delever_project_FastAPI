from database import engine, Base
from models import User, Order, Product

Base.metadata.create_all(bind=engine)




new_user = User(
    username = user.username,
    email = user.mail,
    password = generate_pasword_hash(user.password)
)
