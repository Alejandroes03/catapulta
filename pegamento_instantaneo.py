class PegamentoInstantaneo:
    """Representación simple del pegamento (solo para mensajes)."""
    def __init__(self):
        print("🧴 Pegamento instantáneo: listo.")

    def unir(self, pieza1, pieza2):
        print(f"➡️ Uniendo {pieza1.__class__.__name__} con {pieza2.__class__.__name__}.")