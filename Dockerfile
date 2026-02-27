# Usa uma imagem leve do Python
FROM python:3.11-slim

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Copia o arquivo de dependências primeiro (otimiza o cache do Docker)
COPY requirements.txt .

# Instala as dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código (seu main.py)
COPY main.py .

# Expõe a porta 8080 (padrão que usamos no Flask)
EXPOSE 8080

# Comando para rodar a aplicação
CMD ["python", "main.py"]