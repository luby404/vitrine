# Vitrine

**Uma plataforma onde talentos universitários são apresentados e validados por quem os ensina.**

A Vitrine é uma plataforma que aproxima estudantes universitários de empresas e profissionais, permitindo que professores e profissionais apresentem talentos que consideram preparados para oportunidades no mercado de trabalho.

O objetivo é facilitar a identificação de estudantes com potencial para estágios, trabalhos freelance e oportunidades de emprego.

## Objetivo

Criar um espaço onde o talento académico possa ganhar visibilidade e onde empresas possam encontrar estudantes com competências relevantes para as suas necessidades.

## Funcionalidades do MVP

- Gestão de estudantes.
- Gestão de professores.
- Gestão de áreas de formação e cursos.
- Associação de estudantes aos respetivos professores.
- Disponibilização de perfis para consulta por empresas.

## Funcionalidades futuras

- Painel próprio para professores.
- Sistema de mensagens entre empresas e professores.
- Upload de fotografias dos estudantes.
- Sistema de doações para apoiar a manutenção e evolução da plataforma.

## Decisões técnicas e arquiteturais

Durante o planeamento do MVP, algumas decisões foram tomadas para reduzir a complexidade inicial e concentrar os esforços nas funcionalidades essenciais.

**1. Utilização do Django Admin**

Optei por não desenvolver um painel administrativo personalizado para professores no MVP. O Django disponibiliza um painel administrativo completo e personalizável, permitindo centralizar inicialmente as operações de gestão sem aumentar significativamente o tempo de desenvolvimento.

**2. Ausência de imagens no MVP**

A funcionalidade de carregamento de fotografias dos estudantes foi adiada devido aos custos iniciais de hospedagem e armazenamento de ficheiros. No MVP, os perfis serão apresentados através de informações textuais.

**3. Acesso dos professores à plataforma**

Os professores não precisam necessariamente de possuir uma conta para que a plataforma funcione na sua primeira versão.

Por esse motivo, a relação entre professores e utilizadores foi modelada de forma opcional, permitindo que um professor seja registado e associado a estudantes sem precisar de aceder diretamente ao sistema.

## Motivação

A ideia surgiu após um discurso de apresentação realizado por um professor universitário. Depois de uma conversa sobre o assunto, apresentei-lhe a proposta de desenvolver uma plataforma com esse propósito, tendo recebido uma reação positiva.

Como gosto de desafios de engenharia de software, decidi transformar a ideia num projeto real, ficando responsável pelo planeamento, arquitetura, modelação da base de dados e desenvolvimento do backend e frontend.

## Tecnologias utilizadas

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript, Alpine.js
- **Estilização:** Tailwind CSS

## Estado do projeto

Em desenvolvimento — MVP.
