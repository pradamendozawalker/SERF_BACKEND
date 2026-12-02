
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.auth.dependencies import obtener_usuario_actual
from app.reportes.facade import ReporteFinancieroFacade


router = APIRouter(
    prefix="/api/reportes",
    tags=["Reportes"],
    dependencies=[Depends(obtener_usuario_actual)]
)


def obtener_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/financiero")
def generar_reporte_financiero(
    tipo: str,
    fecha_inicio: datetime,
    fecha_fin: datetime,
    periodo: str,
    db: Session = Depends(obtener_db),
    usuario: dict = Depends(obtener_usuario_actual)
):
    if fecha_inicio >= fecha_fin:
        raise HTTPException(
            status_code=400,
            detail="La fecha inicial debe ser anterior a la fecha final."
        )

    facade = ReporteFinancieroFacade()

    try:
        reporte = facade.generar_reporte_desde_db(
            db=db,
            tipo=tipo,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
            periodo=periodo,
            responsable=str(usuario.get("id", "Administrador"))
        )

        return reporte

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
