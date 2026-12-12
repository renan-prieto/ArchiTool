---
name: module-boundaries
description: "Define limites, responsabilidades e contratos entre módulos para manter o projeto coeso e reduzir acoplamento."
---

# Limites entre módulos

- Mantenha cada módulo responsável por uma área funcional identificável e agrupe nele os elementos que mudam juntos.
- Acesse outro módulo por interfaces ou contratos explícitos; evite depender de detalhes internos.
- Coloque funcionalidades compartilhadas em uma camada comum somente quando houver uso realmente compartilhado.
- Evite imports circulares, estado global compartilhado e duplicação de regras de negócio entre módulos.
- Ao alterar um contrato, revise seus consumidores e cubra a integração com testes apropriados.