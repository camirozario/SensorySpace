# SensorySpace

O SensorySpace é uma aplicação web que estima como uma pessoa pode perceber a temperatura de um ambiente interno. Em uma sala de aula a 24 °C, por exemplo, a sensação pode variar conforme a circulação do ar, a roupa e a atividade de quem ocupa o espaço. A aplicação combina essas informações e apresenta uma estimativa em uma escala de sete níveis, de **muito frio (−3)** a **muito quente (+3)**, com **neutro (0)** no centro.

## Objetivo do MVP

Desenvolvido para a Sprint 4 de Engenharia de Software da PUC-Rio, este produto mínimo viável (MVP) demonstra como transformar dados de conforto térmico em uma ferramenta que pode ser usada pelo navegador. O projeto percorre o caminho entre a análise de relatos de ocupantes, o treinamento de um classificador e a entrega de uma previsão por meio de uma API.

O escopo da demonstração é a simulação manual de cenários. Quem usa a aplicação pode manter a temperatura fixa, alterar a velocidade do ar ou o isolamento da roupa e comparar as estimativas. O resultado expressa um padrão aprendido a partir dos dados. A percepção de uma pessoa específica pode variar.

## Como usar

1. Na interface, informe a temperatura do ar (°C), a umidade relativa (%), a velocidade do ar (m/s), o isolamento da roupa (clo) e o nível de atividade metabólica (met).
2. Selecione o tipo de edifício, o sistema de resfriamento, a estação do ano e o clima.
3. Envie o formulário. A API valida os dados e executa o modelo. A interface exibe o valor previsto, sua descrição em português e uma recomendação predefinida para aquela classe.

## Dados e modelo

O [notebook de análise e treinamento](machine%20learning/analiseExploratoria.ipynb) utiliza a versão 2.1.0 da **ASHRAE Global Thermal Comfort Database II**, que reúne medições ambientais, relatos de sensação térmica e informações sobre os edifícios. A variável que o modelo aprende a prever é a sensação relatada pelo ocupante. [Repositório da base ASHRAE](https://github.com/CenterForTheBuiltEnvironment/ashrae-db-II)

O backend em Python usa Flask para servir a interface e a API. A cada previsão, ele carrega os valores recebidos em uma tabela do pandas e aplica um pipeline do scikit-learn que reúne o pré-processamento e o classificador linear de vetores de suporte (`LinearSVC`). O [modelo treinado](backend/models/sensoryspace_model.joblib) acompanha o projeto e permite executar a aplicação diretamente.

## Execução local

Com Python 3.13 instalado, execute os comandos abaixo no PowerShell, a partir da raiz do repositório.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\.venv\Scripts\python.exe backend/app.py
```

Com o servidor em execução, abra a [interface do SensorySpace](http://127.0.0.1:5000/app). Para consultar os campos aceitos e experimentar requisições, acesse a [documentação interativa da API](http://127.0.0.1:5000/docs).

## Avaliação do modelo

O [teste automatizado](backend/tests/test_model.py) executa o modelo sobre um [conjunto de teste](backend/tests/data/sensoryspace_test.csv) e compara as previsões com as sensações relatadas. Para passar, a acurácia deve atingir pelo menos 25% e o F1 macro, pelo menos 0,20. A acurácia mede a proporção total de acertos. O F1 macro dá o mesmo peso a cada classe, inclusive às menos frequentes.

Para executar o teste na raiz do projeto, use o mesmo ambiente da aplicação.

```powershell
.\.venv\Scripts\python.exe -m pytest -q backend/tests/test_model.py
```
