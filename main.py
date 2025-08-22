# Archivo: main.py

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Date
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base
from models import Embarque as EmbarqueModeloPydantic

# --- 1. CONFIGURACIÓN DE LA BASE DE DATOS ---
DATABASE_URL = "postgresql://postgres:4786@localhost/aduanas_db?client_encoding=WIN1252"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# --- 2. MODELO DE LA TABLA EN LA BASE DE DATOS ---
class EmbarqueDB(Base):
    __tablename__ = "embarques"

    # --- Campo Obligatorio ---
    id = Column(Integer, primary_key=True, index=True)
    contenedor = Column(String, nullable=False, index=True)

    # --- Todos los demás campos son opcionales (nullable=True) ---
    titulo = Column(String, nullable=True)
    referencia_cli = Column(String, index=True, nullable=True)
    pedimento = Column(String, nullable=True)
    bl = Column(String, nullable=True)
    cliente = Column(String, nullable=True)
    importador = Column(String, nullable=True)
    cantidad = Column(Integer, nullable=True)
    mercancia = Column(String, nullable=True)
    peso_bruto_kg1 = Column(String, nullable=True)
    agencia = Column(String, nullable=True)
    naviera = Column(String, nullable=True)
    puerto = Column(String, nullable=True)
    arribo_puerto = Column(DateTime, nullable=True)
    modalidad = Column(String, nullable=True)
    carga_tren = Column(DateTime, nullable=True)
    nombre_trans1 = Column(String, nullable=True)
    terminal = Column(String, nullable=True)
    buque_viaje = Column(String, nullable=True)
    programado_tren = Column(DateTime, nullable=True)
    estatus_1 = Column(String, nullable=True)
    fecha_lib_nav = Column(DateTime, nullable=True)
    rojo = Column(String, nullable=True)
    arribado = Column(String, nullable=True)
    fecha_entregado = Column(DateTime, nullable=True)
    fecha_revalidado = Column(DateTime, nullable=True)
    fecha_ped_pagado = Column(DateTime, nullable=True)
    fecha_entrega_doc = Column(DateTime, nullable=True)
    fecha_recepcion_doc = Column(DateTime, nullable=True)
    fecha_de_cita = Column(DateTime, nullable=True)
    fecha_modulacion = Column(DateTime, nullable=True)
    pantaco = Column(DateTime, nullable=True)
    solicitud_revalidado = Column(DateTime, nullable=True)
    solicitud_aplicacion_cargo = Column(DateTime, nullable=True)
    aplicacion_de_cargos = Column(DateTime, nullable=True)
    demoras = Column(Float, nullable=True)
    almacenajes = Column(Float, nullable=True)
    cargos_pesos = Column(Float, nullable=True)
    cargos_dlls = Column(Float, nullable=True)
    monto_anticipo = Column(Float, nullable=True)
    saldo_anticipo = Column(Float, nullable=True)
    fecha_anticipo = Column(DateTime, nullable=True)
    custodia_moneda = Column(Float, nullable=True)
    transporte_moneda = Column(Float, nullable=True)
    otros_pagos_mxn = Column(Float, nullable=True)
    otros_pagos_usd = Column(Float, nullable=True)
    costo_flete_gaf = Column(Float, nullable=True)
    cargos_locales = Column(Float, nullable=True)
    seguridad = Column(Float, nullable=True)
    forwarding_services = Column(Float, nullable=True)
    demoras_parciales = Column(Float, nullable=True)
    revalidacion_tardia = Column(Float, nullable=True)
    cambio_de_aa = Column(Float, nullable=True)
    giro_bancario = Column(Float, nullable=True)
    isd = Column(Float, nullable=True)
    release_fee = Column(Float, nullable=True)
    isps = Column(Float, nullable=True)
    flete_maritimo = Column(Float, nullable=True)
    proteccion_al_cnrt = Column(Float, nullable=True)
    limpieza_de_contenedor = Column(Float, nullable=True)
    garantia = Column(String, nullable=True)
    monto_garantia_pesos = Column(Float, nullable=True)
    monto_garantia_dlls = Column(Float, nullable=True)
    garantia_recuperada = Column(String, nullable=True)
    gar_emp_pago = Column(String, nullable=True)
    gar_bl = Column(String, nullable=True)
    gar_eir = Column(String, nullable=True)
    gar_estatus = Column(String, nullable=True)
    gar_fecha_est = Column(DateTime, nullable=True)
    gar_observaciones = Column(String, nullable=True)
    gar_comp_dev = Column(String, nullable=True)
    gar_fecha_recupera = Column(DateTime, nullable=True)
    observaciones = Column(String, nullable=True)
    carg_observaciones = Column(String, nullable=True)
    direccion_ent = Column(String, nullable=True)
    ams = Column(String, nullable=True)
    ccr = Column(Float, nullable=True)
    rod_comentarios = Column(String, nullable=True)
    observ_revalida = Column(String, nullable=True)
    lili_comentarios = Column(String, nullable=True)
    observaciones_cont = Column(String, nullable=True)
    amp_observaciones = Column(String, nullable=True)
    creado_por = Column(String, nullable=True)
    modificado_por = Column(String, nullable=True)
    creado = Column(DateTime, nullable=True)
    modificado = Column(DateTime, nullable=True)

# Esta línea crea la tabla en la base de datos (si no existe)
Base.metadata.create_all(bind=engine)

# --- 3. INICIALIZACIÓN DE LA APP Y DEPENDENCIAS ---
app = FastAPI(title="API Aduanal Conectada a DB")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- 4. ENDPOINTS (RUTAS DE LA API) ---
@app.get("/")
def leer_raiz():
    return {"mensaje": "API conectada a la base de datos"}

@app.post("/embarques/", response_model=EmbarqueModeloPydantic, status_code=201)
def crear_embarque(embarque: EmbarqueModeloPydantic, db: Session = Depends(get_db)):
    datos_embarque = embarque.model_dump()
    datos_embarque.pop("id", None)
    db_embarque = EmbarqueDB(**datos_embarque)
    db.add(db_embarque)
    db.commit()
    db.refresh(db_embarque)
    return db_embarque

@app.get("/embarques/", response_model=List[EmbarqueModeloPydantic])
def obtener_embarques(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    embarques = db.query(EmbarqueDB).offset(skip).limit(limit).all()
    return embarques

@app.put("/embarques/{embarque_id}", response_model=EmbarqueModeloPydantic)
def actualizar_embarque(embarque_id: int, embarque_actualizado: EmbarqueModeloPydantic, db: Session = Depends(get_db)):
    db_embarque = db.query(EmbarqueDB).filter(EmbarqueDB.id == embarque_id).first()
    if db_embarque is None:
        raise HTTPException(status_code=404, detail="Embarque no encontrado")
    
    datos_actualizados = embarque_actualizado.model_dump(exclude_unset=True)
    for campo, valor in datos_actualizados.items():
        setattr(db_embarque, campo, valor)
    
    db.commit()
    db.refresh(db_embarque)
    return db_embarque

@app.delete("/embarques/{embarque_id}")
def eliminar_embarque(embarque_id: int, db: Session = Depends(get_db)):
    db_embarque = db.query(EmbarqueDB).filter(EmbarqueDB.id == embarque_id).first()
    if db_embarque is None:
        raise HTTPException(status_code=404, detail="Embarque no encontrado")
    
    db.delete(db_embarque)
    db.commit()
    return {"mensaje": f"Embarque con id {embarque_id} eliminado exitosamente"}