# Wi-Fi Capacity Planner

Ferramenta em Python para estimar capacidade de rede Wi-Fi corporativa com base em access points, usuarios conectados, RSSI medio e utilizacao de canal.

Lucas Abreu Pedro criou este projeto para demonstrar infraestrutura de rede, automacao, analise de capacidade, Python, JSON e relatorios tecnicos.

## O que o projeto demonstra

- Analise de access points por capacidade.
- Classificacao de risco por clientes conectados, RSSI e utilizacao.
- Sugestao de acao operacional.
- Entrada e saida em JSON.
- Testes automatizados com Pytest.

## Como executar

```bash
python -m wifi_capacity.cli --input examples/access-points.json --output wifi-capacity-report.json
python -m pytest
```

## Cenario de portfolio

O projeto se conecta a experiencias de administracao de Wi-Fi corporativo, planejamento de capacidade e melhoria continua de infraestrutura.
