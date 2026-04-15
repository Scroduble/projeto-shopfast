# ShopFast Mini-SQAP

# ShopFast Governance: Quality Gate & Risk Mitigation
**Responsável:** Gabryel Mariano da Silva (2320877)
**Cargo:** Arquiteto de Qualidade (SQA)

## Política do Quality Gate (IEEE 730)

**Regra 1 — Gate de Autorização Financeira (bloqueio de merge):**  
Nenhuma alteração pode chegar à branch principal sem evidência automatizada de que o cupom `BLACK50` só é aceito quando o pagamento está autorizado e o saldo/limite disponível cobre o valor final do pedido (itens + frete, após desconto). Qualquer cenário com saldo zerado, autorização ausente ou total insuficiente deve falhar fechado.

**Regra 2 — Gate de Segregação de Responsabilidades (bloqueio de release):**  
O cálculo de cupom/frete deve permanecer em serviço de domínio puro, sem chamadas diretas a expedição, fila, gateway de pagamento ou persistência. Se a mudança misturar regra de negócio com integração, o pipeline deve reprovar automaticamente a versão.

> Enforcement: branch protection + CI obrigatório + testes de contrato + cobertura mínima + quality gate estático. Sem aprovação automática, sem deploy.

## Sumário Executivo (Gestão de Risco)

**Matriz Probabilidade × Impacto:**  
Evento: despacho de milhares de itens sem pagamento validado. **Probabilidade: Alta** sob pressão de prazo e pressa de implementação. **Impacto: Crítico** por gerar perda financeira imediata, chargeback, ruptura logística e dano reputacional. Classificação final: **Risco Extremo**.

O SQA documentado reduz o Change Failure Rate porque desloca a validação para a origem: o merge só ocorre quando o pipeline comprova o comportamento esperado em cenários de pagamento, cupom e frete. Assim, a falha deixa de depender de revisão manual ou de esperança operacional e passa a ser bloqueada por processo, teste e política de versão.

Com isso, a plataforma evita liberar código que “funciona na tela” mas quebra a operação. A governança preventiva impede regressões de alta severidade antes da produção, reduzindo retrabalho, incidentes e reversões de deploy.

## Snippet de Regra de Negócio

Veja `src/checkout_policy.py`.
