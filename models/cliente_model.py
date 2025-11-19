from database import db

class Cliente(db.Model):
    __tablename__ = "clientes"
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80),nullable=False)
    email = db.Column(db.String(100),nullable=False)
    telefono = db.Column(db.String(20),nullable=False)
    
    # Relacion 1:N
    ventas = db.relationship('Venta', back_populates='cliente')
    
    # Constructor
    def __init__(self, nombre, email, telefono):
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
    
    def save(self):
        db.session.add(self)
        db.session.commit()
     
    @staticmethod
    def get_all():
        return Cliente.query.all()
    
    @staticmethod
    def get_by_id(id):
        return Cliente.query.get(id)
    
    # Funcion para que cada campo debe de tener un valor 
    def update(self, nombre=None, email=None, telefono=None):
        if nombre:
            self.nombre = nombre
        if email:
            self.email = email
        if telefono:
            self.telefono = telefono
        db.session.commit()
    
    def delete(self):
        db.session.delete(self)
        db.session.commit()