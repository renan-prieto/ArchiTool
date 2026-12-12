---
name: configuration-management
description: "Orienta a organização da configuração do projeto, suas variáveis de ambiente e os limites entre ambiente e código."
---

# Gerenciamento de configuração

- Mantenha configurações por ambiente fora da lógica de negócio e use um ponto de leitura consistente.
- Forneça exemplos de nomes e valores seguros em arquivos de exemplo, sem incluir credenciais ou segredos reais.
- Valide configurações obrigatórias no início da aplicação e apresente erros que indiquem como corrigi-las.
- Defina padrões seguros para valores opcionais e documente diferenças relevantes entre ambientes.
- Ao adicionar uma configuração, atualize exemplos, documentação e testes que dependam dela.