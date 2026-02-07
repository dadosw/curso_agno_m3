# ----------------------------------------------------------------------------
# Conta Corrente Bancária - FastAPI
# Gerenciar saques e depósitos de clientes
# ----------------------------------------------------------------------------

# IMPORTS =====================================================================
from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel, Field

# INICIALIZAÇÃO DO APP ========================================================
app = FastAPI(title="Conta Bancária - Conta Corrente")

# Adcionar clientes (simulação de banco de dados)
db_clientes = {
    "Joao": 0,
    "Maria": 0,
    "Pedro": 0,
}

# Criar uma classe para as movimentações (saques e depósitos). OBS: usar Pydantic (para não acontecer erros)


class Movimentacao(BaseModel):
    cliente: str = Field(..., description="Nome do cliente", example="Joao")
    valor: float = Field(..., gt=0,
                         description="Valor da movimentação", example=100.0)


# Criar um endpoint HOME (raiz)
@app.get("/")
def read_root():
    return {"message": "Bem-vindo à Conta Bancária - Conta Corrente"}

# Criar um endpoint para consultar o saldo


@app.post("/saldo/")
def saldo(cliente: str):
    if cliente in db_clientes:
        return {"cliente": cliente, "saldo": db_clientes[cliente]}
    else:
        return {"error": "Cliente não encontrado"}

# Criar um endpoint para realizar saques


@app.post("/saque/")
def saque(movimentacao: Movimentacao):
    cliente = movimentacao.cliente
    valor = movimentacao.valor
    if cliente in db_clientes:
        if db_clientes[cliente] >= valor:
            db_clientes[cliente] -= valor
            return {"cliente": cliente, "novo_saldo": db_clientes[cliente]}
        else:
            return {"error": "Saldo insuficiente"}
    else:
        return {"error": "Cliente não encontrado"}

# Criar um endpoint para realizar depósitos


@app.post("/deposito/")
def deposito(movimentacao: Movimentacao):
    cliente = movimentacao.cliente
    valor = movimentacao.valor
    if cliente in db_clientes:
        db_clientes[cliente] += valor
        return {"cliente": cliente, "novo_saldo": db_clientes[cliente]}
    else:
        return {"error": "Cliente não encontrado"}


if __name__ == "__main__":
    uvicorn.run("exemplo2:app", host="0.0.0.0", port=8000, reload=True)
