# Cifra de César

> 🟢 Júnior — Criptografia clássica com cifração, decifração e força bruta

## Diagrama

```mermaid
flowchart TD
    A([Texto]) --> B{Modo}
    B -->|Cifrar| C[shift positivo]
    B -->|Decifrar| D[shift negativo]
    B -->|Força bruta| E[Tentar ROT 1-25]
    C & D --> F[Iterar caracteres]
    F --> G{É letra?}
    G -->|Sim| H[Aplicar deslocamento mod 26]
    G -->|Não| I[Manter caractere]
    H & I --> J[Retornar resultado]
```

## Tecnologias

- Python 3.11+

## Como usar

```bash
python main.py
```

## Estrutura

```
cifra-cesar-py/
└── main.py
```
