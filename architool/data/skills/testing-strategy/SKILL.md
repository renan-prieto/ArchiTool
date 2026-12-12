---
name: testing-strategy
description: "Organiza testes de acordo com as camadas, módulos e contratos do projeto e orienta a validação de mudanças estruturais."
---

# Estratégia de testes

- Organize os testes de forma que seja fácil relacioná-los aos módulos e responsabilidades que cobrem.
- Teste regras de negócio isoladamente e use testes de integração para validar contratos entre componentes.
- Para mudanças na estrutura, valide imports, inicialização, configuração e comandos usados pelo projeto.
- Mantenha fixtures e utilitários de teste compartilhados em um local claro, sem acoplá-los à implementação interna.
- Execute os testes relevantes após mudanças e atualize a cobertura quando o comportamento ou um contrato mudar.