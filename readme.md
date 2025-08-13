# Audio Recorder

Este projeto é um script Python para gravação automática de áudio ambiente, ideal para monitorar transmissões de rádio amador (foi criado para isso). O programa detecta sons relevantes e salva automaticamente trechos de áudio com duração superior a 2 segundos, permitindo que você escute apenas os momentos importantes posteriormente.

## Como funciona

- O script monitora o microfone em tempo real.  
- Quando detecta um som acima de um determinado nível de volume, começa a gravar.  
- Se o áudio capturado durar mais de 2 segundos (como tudo no código, isso pode ser alterado), o trecho é salvo automaticamente em um arquivo.  
- Trechos curtos ou ruídos são descartados.

## Requisitos

- Python 3.x  
- Bibliotecas: `sounddevice`, `numpy`, `scipy`  
- **ffmpeg** instalado e disponível no PATH do sistema

## Uso

1. Crie e ative um ambiente virtual (venv) para o projeto:

```bash
python -m venv venv
# No Windows:
venv\Scripts\activate
# No Linux/Mac:
source venv/bin/activate
```

2. Instale as dependências dentro do ambiente virtual:

```bash
pip install sounddevice numpy scipy
```

3. Execute o script Python.

Os arquivos de áudio relevantes serão salvos automaticamente na pasta do projeto.

## Aplicações

- Monitoramento de rádio amador  
- Gravação de reuniões ou ambientes  
- Captura de eventos sonoros relevantes  

## Licença

Este projeto é de uso pessoal e pode ser adaptado conforme sua necessidade.

