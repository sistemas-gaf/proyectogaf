# Archivo: models.py

from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class Embarque(BaseModel):
    # --- El único campo OBLIGATORIO ---
    contenedor: str

    # --- Todos los demás campos son OPCIONALES ---
    id: Optional[int] = None
    titulo: Optional[str] = None
    referencia_cli: Optional[str] = None
    pedimento: Optional[str] = None
    bl: Optional[str] = None
    cliente: Optional[str] = None
    importador: Optional[str] = None
    cantidad: Optional[int] = None
    mercancia: Optional[str] = None
    peso_bruto_kg1: Optional[str] = None
    agencia: Optional[str] = None
    naviera: Optional[str] = None
    puerto: Optional[str] = None
    arribo_puerto: Optional[datetime] = None
    modalidad: Optional[str] = None
    carga_tren: Optional[datetime] = None
    nombre_trans1: Optional[str] = None
    terminal: Optional[str] = None
    buque_viaje: Optional[str] = None
    programado_tren: Optional[datetime] = None
    estatus_1: Optional[str] = None
    fecha_lib_nav: Optional[datetime] = None
    rojo: Optional[str] = None
    arribado: Optional[str] = None
    fecha_entregado: Optional[datetime] = None
    fecha_revalidado: Optional[datetime] = None
    fecha_ped_pagado: Optional[datetime] = None
    fecha_entrega_doc: Optional[datetime] = None
    fecha_recepcion_doc: Optional[datetime] = None
    fecha_de_cita: Optional[datetime] = None
    fecha_modulacion: Optional[datetime] = None
    pantaco: Optional[datetime] = None
    solicitud_revalidado: Optional[datetime] = None
    solicitud_aplicacion_cargo: Optional[datetime] = None
    aplicacion_de_cargos: Optional[datetime] = None
    demoras: Optional[float] = None
    almacenajes: Optional[float] = None
    cargos_pesos: Optional[float] = None
    cargos_dlls: Optional[float] = None
    monto_anticipo: Optional[float] = None
    saldo_anticipo: Optional[float] = None
    fecha_anticipo: Optional[datetime] = None
    custodia_moneda: Optional[float] = None
    transporte_moneda: Optional[float] = None
    otros_pagos_mxn: Optional[float] = None
    otros_pagos_usd: Optional[float] = None
    costo_flete_gaf: Optional[float] = None
    cargos_locales: Optional[float] = None
    seguridad: Optional[float] = None
    forwarding_services: Optional[float] = None
    demoras_parciales: Optional[float] = None
    revalidacion_tardia: Optional[float] = None
    cambio_de_aa: Optional[float] = None
    giro_bancario: Optional[float] = None
    isd: Optional[float] = None
    release_fee: Optional[float] = None
    isps: Optional[float] = None
    flete_maritimo: Optional[float] = None
    proteccion_al_cnrt: Optional[float] = None
    limpieza_de_contenedor: Optional[float] = None
    garantia: Optional[str] = None
    monto_garantia_pesos: Optional[float] = None
    monto_garantia_dlls: Optional[float] = None
    garantia_recuperada: Optional[str] = None
    gar_emp_pago: Optional[str] = None
    gar_bl: Optional[str] = None
    gar_eir: Optional[str] = None
    gar_estatus: Optional[str] = None
    gar_fecha_est: Optional[datetime] = None
    gar_observaciones: Optional[str] = None
    gar_comp_dev: Optional[str] = None
    gar_fecha_recupera: Optional[datetime] = None
    observaciones: Optional[str] = None
    carg_observaciones: Optional[str] = None
    direccion_ent: Optional[str] = None
    ams: Optional[str] = None
    ccr: Optional[float] = None
    rod_comentarios: Optional[str] = None
    observ_revalida: Optional[str] = None
    lili_comentarios: Optional[str] = None
    observaciones_cont: Optional[str] = None
    amp_observaciones: Optional[str] = None
    creado_por: Optional[str] = None
    modificado_por: Optional[str] = None
    creado: Optional[datetime] = None
    modificado: Optional[datetime] = None

    class Config:
        from_attributes = True