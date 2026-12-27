# Conteúdo do Guia trabalhista do NEXUM RH.
# Regra da casa: toda regra cita o artigo da lei e o link oficial; nada de regra inventada.
# Formato do texto: linha começando com "- " vira item de lista; **negrito**; [[slug|texto]] liga para outro artigo do guia;
# [texto](https://...) liga para fora.
from fontes import *

ART = []
def A(slug, titulo, cat, norma, desc, lead, resumo, secoes, faq=(), fontes=(), tags='', novo=False, destaque=False, pub='2026-10-11', cta=None):
    ART.append(dict(slug=slug, titulo=titulo, cat=cat, norma=norma, desc=desc, lead=lead, resumo=list(resumo), secoes=list(secoes),
                    faq=list(faq), fontes=list(fontes), tags=tags, novo=novo, destaque=destaque, pub=pub, cta=cta))

HOJE = '2026-12-27'

# ======================================================================
# JORNADA E PONTO
# ======================================================================
A('escala-5x2-jornada-42-horas', 'Escala 5x2 e jornada de 42 horas: o que muda com a EC 141/2026', 'Jornada e ponto',
  'CF, art. 7º, XIII e XV; EC 141/2026, arts. 2º a 8º',
  'Desde 16/12/2026 a jornada vai até 42 horas por semana, com dois dias de repouso. Em 16/12/2027, 40 horas. Veja prazos, divisor e o eSocial.',
  'A Emenda Constitucional 141, publicada em 16 de outubro de 2026, acabou com a escala 6x1 como regra. A partir de 16 de dezembro de 2026 a jornada normal vai até 42 horas por semana, com dois dias de repouso remunerado, e em 16 de dezembro de 2027 cai para 40 horas.',
  ['Até 8 horas por dia continua sendo o limite diário.',
   'Desde 16/12/2026: até 42 horas por semana e dois dias de repouso semanal remunerado, um deles de preferência no domingo.',
   'A partir de 16/12/2027: até 40 horas por semana.',
   'O salário não pode ser reduzido por causa da jornada menor, nem os pisos salariais.',
   'A nova jornada de cada funcionário vai para o eSocial (S-2206) até 15/01/2027.'],
  [('O que a emenda mudou na Constituição', [
      'A EC 141/2026 deu nova redação ao art. 7º da Constituição:',
      '- **Inciso XIII:** a jornada normal é de até 8 horas por dia e 40 horas por semana, com compensação de horários e redução de jornada por acordo ou convenção coletiva.',
      '- **Inciso XV:** o repouso semanal remunerado passa a ser de dois dias, de preferência um deles no domingo.',
      '- **§ 2º:** em caráter excepcional, convenção ou acordo coletivo pode criar um regime compensatório que garanta, na média do mês, dois repousos por semana, com pelo menos uma folga a cada semana de trabalho.',
      '- **§ 3º:** uma lei poderá prever regimes diferentes de jornada e repouso, respeitados esses limites.']),
   ('O calendário da transição', [
      'O art. 6º da emenda fez a redução em duas etapas, contadas da publicação (16/10/2026):',
      '- **16/12/2026 (dois meses depois):** a jornada normal não pode passar de 42 horas por semana, e passam a valer os dois dias de repouso (art. 10, I).',
      '- **16/12/2027 (um ano depois):** a jornada normal não pode passar de 40 horas por semana.',
      'Também em 16/12/2026, as cláusulas de convenções e acordos coletivos que forem contra a emenda deixam de valer (art. 3º). Revise a convenção da sua categoria com o contador ou o sindicato.']),
   ('Salário, divisor e valor da hora', [
      'A emenda vale para os contratos que já existiam e proíbe qualquer redução de salário, nominal ou proporcional, inclusive dos pisos (art. 2º).',
      'Com menos horas no mês e o mesmo salário, o valor da hora de quem ganha por mês sobe. Na prática, o divisor usado no cálculo da hora acompanha a jornada semanal multiplicada por 5:',
      '- **44 horas por semana:** divisor 220.',
      '- **42 horas por semana (desde 16/12/2026):** divisor 210.',
      '- **40 horas por semana (desde 16/12/2027):** divisor 200.',
      'Exemplo: salário de R$ 2.100 com 42 horas semanais dá R$ 10,00 por hora (2.100 ÷ 210). A hora extra com 50% fica em R$ 15,00. Esse valor também entra nas faltas, no DSR e no adicional noturno.',
      'Quem já trabalhava 40 horas ou menos não tem a jornada reduzida de novo, mas ganha os dois dias de repouso (art. 4º).']),
   ('Quem fica de fora do controle de jornada', [
      'O art. 8º da emenda tira das regras de duração do trabalho e de controle de jornada o empregado com diploma de nível superior que ganha por mês pelo menos duas vezes e meia o teto dos benefícios do INSS, salvo se a empresa quiser manter o controle ou se a convenção coletiva previr. A regra não vale para empregados públicos.',
      'Para micro e pequenas empresas e MEI, a emenda permite que uma lei complementar crie medidas de transição, desde que o nível de emprego seja mantido (art. 5º). Até essa lei existir, valem as regras gerais.']),
   ('Passo a passo para a loja', [
      '- Liste quem trabalha mais de 42 horas ou mais de cinco dias por semana.',
      '- Monte a nova escala (por exemplo, 5x2 com 8h24 por dia, ou 8 horas em quatro dias e 10 horas num dia, respeitando o limite diário e o acordo de compensação).',
      '- Formalize a mudança com aditivo ao contrato e guarde a assinatura.',
      '- Informe a nova jornada de cada funcionário no eSocial pelo evento S-2206 até 15/01/2027, inclusive de quem já cumpria o novo limite. Nas admissões a partir de 16/12/2026, a nova jornada já vai no S-2200.',
      '- Atualize o valor da hora na folha, no banco de horas e nas horas extras.',
      'Veja também a página [Fim da escala 6x1](../fim-da-escala-6x1.html), com o passo a passo no NEXUM RH.'])],
  faq=[('A loja ainda pode ter escala 6x1?', 'Como regra, não: desde 16/12/2026 o repouso é de dois dias por semana. Um regime diferente só vale se estiver em convenção ou acordo coletivo e garantir, na média do mês, dois repousos por semana e pelo menos uma folga a cada semana de trabalho (CF, art. 7º, § 2º).'),
       ('Posso reduzir o salário de quem passou para 42 horas?', 'Não. O art. 2º da emenda proíbe qualquer redução salarial, inclusive proporcional, e protege também os pisos salariais.'),
       ('O limite de 8 horas por dia mudou?', 'Não. O inciso XIII continua com 8 horas por dia. A compensação de horários depende de acordo ou convenção coletiva, e a CLT limita a 10 horas por dia no banco de horas (art. 59, § 2º).'),
       ('Até quando informar o eSocial?', 'O eSocial informou o prazo de 15/01/2027 para o evento S-2206 de todos os vínculos ativos, segundo notícia publicada em 27/11/2026.')],
  fontes=[('Emenda Constitucional 141/2026', EC141), ('Constituição Federal, art. 7º', CF), ('eSocial: prazo para informar as novas jornadas', ESOCIAL_5X2)],
  tags='6x1 5x2 escala fim da escala 6x1 42 horas 40 horas reducao da jornada pec divisor 210 200 emenda 141 folga dois dias repouso',
  novo=True, destaque=True, pub=HOJE, cta='escala')

A('jornada-de-trabalho', 'Jornada de trabalho: limites diário e semanal em 2026 e 2027', 'Jornada e ponto',
  'CF, art. 7º, XIII (EC 141/2026); CLT, art. 58',
  'Jornada de até 8 horas por dia e 42 horas por semana desde 16/12/2026, e 40 horas a partir de 16/12/2027. Veja as regras e as exceções.',
  'A jornada normal é de até 8 horas por dia. O limite semanal caiu de 44 para 42 horas em 16/12/2026 e cai para 40 horas em 16/12/2027, por causa da Emenda Constitucional 141/2026.',
  ['Limite diário: 8 horas (CLT, art. 58, e CF, art. 7º, XIII).',
   'Limite semanal: 42 horas desde 16/12/2026 e 40 horas desde 16/12/2027.',
   'Dois dias de repouso por semana desde 16/12/2026.',
   'Até 2 horas extras por dia (CLT, art. 59).'],
  [('Os limites que valem hoje', [
      'O art. 58 da CLT fixa a jornada normal em até 8 horas por dia. A Constituição, com a redação da EC 141/2026, limita a semana a 40 horas, com a transição do art. 6º da emenda: 42 horas de 16/12/2026 a 15/12/2027 e 40 horas a partir de 16/12/2027.',
      'Antes da emenda, o limite era de 44 horas semanais. A Lei 12.790/2013, dos comerciários, também falava em 44 horas, mas o limite da Constituição é o que vale agora.']),
   ('Compensação e acordos', [
      'A Constituição permite compensar horários e reduzir a jornada por acordo ou convenção coletiva. Na CLT:',
      '- [[horas-extras|Horas extras]]: até 2 por dia, com adicional mínimo de 50%.',
      '- [[banco-de-horas|Banco de horas]]: compensação em até 6 meses por acordo individual escrito, ou 1 ano por acordo ou convenção coletiva, sem passar de 10 horas por dia.',
      '- [[intervalo-para-almoco-intrajornada|Intervalo]] e [[intervalo-entre-jornadas-interjornada|descanso entre jornadas]] continuam obrigatórios.']),
   ('Na prática', [
      'Uma escala 5x2 de segunda a sexta com 8 horas por dia soma 40 horas e já atende ao limite de 2027. Para usar as 42 horas até dezembro de 2027, a empresa pode, por exemplo, distribuir 8h24 por dia em cinco dias, sempre registrando no ponto e no contrato. Veja o guia completo da [[escala-5x2-jornada-42-horas|escala 5x2]].'])],
  faq=[('Quem trabalha 6 horas por dia é afetado?', 'Quem já tinha jornada de 40 horas ou menos não tem redução de horas, mas passa a ter direito aos dois dias de repouso semanal (EC 141/2026, art. 4º).'),
       ('Gerente tem limite de jornada?', 'O art. 62 da CLT exclui do controle de jornada os gerentes com poder de gestão que recebem gratificação de pelo menos 40% sobre o salário do cargo efetivo. A EC 141/2026 também exclui o empregado com diploma de nível superior que ganha duas vezes e meia o teto do INSS ou mais.')],
  fontes=[('Constituição Federal, art. 7º, XIII', CF), ('Emenda Constitucional 141/2026', EC141), ('CLT, art. 58', clt('58'))],
  tags='jornada 8 horas 44 horas 42 horas 40 horas semanais limite carga horaria', pub='2026-10-11', cta='ponto')

A('horas-extras', 'Horas extras: limite por dia, adicional e cálculo', 'Jornada e ponto',
  'CF, art. 7º, XVI; CLT, art. 59', 'Até 2 horas extras por dia, com adicional mínimo de 50%. Veja como calcular a hora com o divisor da nova jornada.',
  'A CLT permite até 2 horas extras por dia, por acordo individual, acordo coletivo ou convenção coletiva. Cada hora extra vale, no mínimo, 50% a mais do que a hora normal.',
  ['Máximo de 2 horas extras por dia (CLT, art. 59).', 'Adicional mínimo de 50% (CF, art. 7º, XVI); a convenção pode prever mais.',
   'Feriado trabalhado sem folga é pago em dobro (Lei 605/1949, art. 9º).', 'Com a jornada de 42 horas, o divisor da hora passa a ser 210.'],
  [('O que diz a lei', [
      'O art. 59 da CLT diz que a jornada pode ser acrescida de horas extras em número não superior a duas, por acordo individual, convenção coletiva ou acordo coletivo. A Constituição garante remuneração superior em pelo menos 50% à do horário normal.',
      'Horas que não forem compensadas no prazo do [[banco-de-horas|banco de horas]] devem ser pagas como extras.']),
   ('Como calcular', [
      '- **Valor da hora:** salário mensal ÷ divisor. Com 42 horas semanais, o divisor é 210; com 44 horas, era 220; com 40 horas, 200.',
      '- **Hora extra a 50%:** valor da hora × 1,5.',
      '- **Exemplo:** salário de R$ 1.890 ÷ 210 = R$ 9,00 a hora. A hora extra sai por R$ 13,50.',
      'As horas extras feitas com habitualidade refletem no DSR, nas férias, no 13º e no FGTS.']),
   ('Cuidados', [
      '- Respeite o limite de 2 horas por dia e o [[intervalo-entre-jornadas-interjornada|descanso de 11 horas]] entre um dia e outro.',
      '- Confira na convenção coletiva se o adicional é maior que 50% e se há regra própria para domingos.',
      '- O registro de ponto é a prova das horas feitas.'])],
  faq=[('Domingo trabalhado é hora extra a 100%?', 'A lei garante o pagamento em dobro do feriado trabalhado sem folga (Lei 605/1949, art. 9º). Para domingos, o percentual depende de haver ou não folga compensatória e do que diz a convenção coletiva da categoria.'),
       ('Posso pagar as horas extras como valor fixo todo mês?', 'O pagamento deve corresponder às horas efetivamente feitas e registradas. Um valor fixo que não corresponde ao ponto pode gerar cobrança de diferenças.')],
  fontes=[('CLT, art. 59', clt('59')), ('Constituição Federal, art. 7º, XVI', CF), ('Lei 605/1949, art. 9º', L605)],
  tags='hora extra 50% adicional duas horas por dia calculo divisor 220 210 200', cta='ponto')

A('banco-de-horas', 'Banco de horas: prazos de compensação e regras', 'Jornada e ponto',
  'CLT, art. 59, §§ 2º, 5º e 6º', 'Compensação em 6 meses por acordo individual, 1 ano por acordo coletivo e no mesmo mês por acordo tácito. Veja os cuidados.',
  'O banco de horas permite trocar horas a mais num dia por folga em outro, sem pagar adicional de hora extra, desde que a compensação aconteça dentro do prazo da lei.',
  ['Acordo individual escrito: compensação em até 6 meses (art. 59, § 5º).', 'Acordo ou convenção coletiva: até 1 ano (art. 59, § 2º).',
   'Dentro do mesmo mês: vale até acordo tácito (art. 59, § 6º).', 'Nunca mais de 10 horas trabalhadas por dia.'],
  [('Os três tipos de compensação', [
      '- **Mesmo mês:** a compensação pode ser feita por acordo individual, escrito ou tácito (§ 6º).',
      '- **Até 6 meses:** exige acordo individual escrito (§ 5º).',
      '- **Até 1 ano:** exige acordo ou convenção coletiva (§ 2º).',
      'Em qualquer caso, a soma da jornada do dia não pode passar de 10 horas.']),
   ('O que acontece com as horas que sobram', [
      'Horas não compensadas no prazo são pagas como horas extras, com o adicional. Na rescisão, o saldo positivo também é pago como hora extra.']),
   ('Boas práticas', [
      '- Mostre o saldo para o funcionário todo mês.',
      '- Combine as folgas com antecedência e registre no ponto.',
      '- Com a [[escala-5x2-jornada-42-horas|jornada de 42 horas]], recalcule o valor da hora para pagar saldos.'])],
  faq=[('Banco de horas negativo pode ser descontado na rescisão?', 'Depende do que foi combinado no acordo ou na convenção coletiva. Sem previsão, o desconto é discutível; confira com o contador antes.')],
  fontes=[('CLT, art. 59', clt('59'))], tags='banco de horas compensacao 6 meses um ano acordo individual tacito saldo', cta='ponto')

A('intervalo-para-almoco-intrajornada', 'Intervalo para almoço (intrajornada): duração e multa', 'Jornada e ponto',
  'CLT, arts. 71 e 611-A, III', 'Mais de 6 horas de trabalho: intervalo de 1 a 2 horas. De 4 a 6 horas: 15 minutos. Veja quando pode ser de 30 minutos.',
  'Quem trabalha mais de 6 horas seguidas tem direito a um intervalo de pelo menos 1 hora e no máximo 2 horas para descanso e alimentação. Entre 4 e 6 horas, o intervalo é de 15 minutos.',
  ['Jornada acima de 6 horas: mínimo de 1 hora, máximo de 2 horas.', 'Jornada de 4 a 6 horas: 15 minutos.',
   'O intervalo não conta como hora trabalhada.', 'Convenção coletiva pode reduzir para 30 minutos (art. 611-A, III).'],
  [('O que diz a lei', [
      'O art. 71 da CLT garante o intervalo e o § 1º trata da jornada de 4 a 6 horas. Pelo § 4º, se o intervalo não for dado ou for dado só em parte, a empresa paga apenas o tempo que faltou, com 50% de adicional, como indenização.',
      'O art. 611-A, III permite que a convenção ou o acordo coletivo reduza o intervalo para no mínimo 30 minutos em jornadas acima de 6 horas.']),
   ('Exemplo', [
      'Um vendedor com intervalo de 40 minutos numa jornada de 8 horas, sem convenção que permita reduzir, tem direito a receber 20 minutos com 50% de adicional por dia.']),
   ('Cuidados', ['- Registre no ponto a saída e a volta do intervalo.', '- Na loja com poucos funcionários, faça uma escala de almoço para não deixar ninguém sem intervalo.'])],
  faq=[('O intervalo pode ser dividido?', 'A CLT não prevê fracionar o intervalo de 1 hora em jornadas comuns. Algumas categorias têm regras próprias na convenção coletiva.')],
  fontes=[('CLT, art. 71', clt('71')), ('CLT, art. 611-A', clt('611a'))],
  tags='intervalo almoco intrajornada 1 hora 15 minutos 30 minutos refeicao', cta='ponto')

A('intervalo-entre-jornadas-interjornada', 'Intervalo entre jornadas (interjornada): 11 horas de descanso', 'Jornada e ponto',
  'CLT, art. 66', 'Entre o fim de uma jornada e o início da próxima, pelo menos 11 horas seguidas de descanso.',
  'Entre o fim de um dia de trabalho e o início do seguinte deve haver pelo menos 11 horas seguidas de descanso.',
  ['Mínimo de 11 horas seguidas entre duas jornadas (art. 66).', 'Vale também para quem fecha a loja à noite e abre no dia seguinte.'],
  [('O que diz a lei', ['O art. 66 da CLT determina um período mínimo de 11 horas consecutivas de descanso entre duas jornadas de trabalho.']),
   ('Exemplo', ['Quem sai às 22h só pode voltar a partir das 9h do dia seguinte. A escala "fecha e abre" (sair às 22h e entrar às 7h) desrespeita a regra.']),
   ('Cuidados', ['- Confira as trocas de turno feitas em cima da hora.', '- O repouso semanal (agora de dois dias) é somado a essas 11 horas.'])],
  fontes=[('CLT, art. 66', clt('66'))], tags='interjornada 11 horas descanso entre jornadas fecha abre', cta='ponto')

A('trabalho-aos-domingos-no-comercio', 'Trabalho aos domingos no comércio: o que a lei permite', 'Jornada e ponto',
  'Lei 10.101/2000, art. 6º; CF, art. 7º, XV (EC 141/2026)',
  'O comércio pode abrir aos domingos, respeitada a lei municipal, mas a folga tem que cair num domingo pelo menos uma vez a cada três semanas.',
  'O comércio em geral pode funcionar aos domingos, desde que respeite a lei do município. Em troca, o repouso semanal de cada funcionário precisa cair num domingo pelo menos uma vez a cada três semanas.',
  ['Trabalho aos domingos no comércio é permitido (Lei 10.101/2000, art. 6º).', 'É preciso respeitar a lei municipal sobre o funcionamento do comércio.',
   'A folga deve coincidir com o domingo pelo menos uma vez no período máximo de três semanas.', 'Desde 16/12/2026 são dois dias de repouso por semana, um deles de preferência no domingo.'],
  [('O que diz a lei', [
      'O art. 6º da Lei 10.101/2000 autoriza o trabalho aos domingos nas atividades do comércio em geral, observada a legislação municipal. O parágrafo único manda que o repouso semanal remunerado coincida, pelo menos uma vez no período máximo de três semanas, com o domingo, respeitadas as demais normas de proteção ao trabalho e as da convenção coletiva.',
      'Com a EC 141/2026, o repouso semanal passou a ser de dois dias, de preferência um deles no domingo (CF, art. 7º, XV).']),
   ('Domingo não é feriado', [
      'Para domingos, a lei não exige autorização em convenção coletiva, só o respeito à lei municipal e ao rodízio. Para [[feriados|feriados]] a regra é outra: desde a Portaria MTE 1.316/2026, o comércio em geral só trabalha em feriado com autorização em convenção coletiva.']),
   ('Como montar o rodízio', [
      '- Divida a equipe em grupos e faça cada grupo folgar um domingo a cada três semanas, no máximo.',
      '- Some a folga de domingo à segunda folga da semana para chegar aos dois dias de repouso.',
      '- Confira na convenção coletiva se há pagamento extra, vale-refeição ou limite de domingos seguidos.',
      '- Registre a escala com antecedência e guarde a prova da folga.'])],
  faq=[('Domingo trabalhado sem folga na semana é pago em dobro?', 'Se o funcionário trabalha no domingo e não tem a folga compensatória, o repouso não foi concedido. A Lei 605/1949 trata do pagamento em dobro para feriados (art. 9º), e a jurisprudência aplica a mesma lógica ao repouso semanal não concedido. Confira também a convenção coletiva.')],
  fontes=[('Lei 10.101/2000, art. 6º', L10101), ('Constituição Federal, art. 7º, XV', CF)],
  tags='domingo trabalhar domingo comercio rodizio tres semanas folga dominical', novo=True, pub=HOJE, cta='escala')

A('descanso-semanal-remunerado-dsr-e-domingos', 'Descanso semanal remunerado (DSR): agora são dois dias', 'Jornada e ponto',
  'CF, art. 7º, XV (EC 141/2026); CLT, art. 67; Lei 605/1949',
  'Desde 16/12/2026 o repouso semanal remunerado é de dois dias, um deles de preferência no domingo. Veja como fica a escala e quando o DSR pode ser descontado.',
  'O repouso semanal remunerado é a folga paga da semana. Com a EC 141/2026, desde 16 de dezembro de 2026 ele passou a ser de dois dias, um deles de preferência no domingo.',
  ['Dois dias de repouso por semana desde 16/12/2026 (CF, art. 7º, XV).', 'Um deles de preferência no domingo.',
   'No comércio, a folga cai no domingo pelo menos uma vez a cada três semanas (Lei 10.101/2000, art. 6º).',
   'Falta sem justificativa na semana pode tirar a remuneração do DSR (Lei 605/1949, art. 6º).'],
  [('O que mudou', [
      'Antes da emenda, o repouso era de 24 horas seguidas por semana (CLT, art. 67, e Lei 605/1949, art. 1º). A nova redação do art. 7º, XV, da Constituição garante dois dias de repouso semanal remunerado. Como a Constituição está acima das leis, vale o novo mínimo.',
      'Convenção ou acordo coletivo pode criar, em caráter excepcional, um regime compensatório com média de dois repousos por semana no mês e pelo menos uma folga a cada semana de trabalho (art. 7º, § 2º). Veja mais no guia da [[escala-5x2-jornada-42-horas|escala 5x2]].']),
   ('Quando o DSR é descontado', [
      'Pelo art. 6º da Lei 605/1949, o empregado só recebe o repouso se trabalhou a semana inteira, cumprindo o horário. A falta justificada (por exemplo, [[atestado-medico|atestado médico]] ou as [[faltas-justificadas-por-lei|faltas previstas em lei]]) não tira o DSR.']),
   ('DSR sobre horas extras e comissões', [
      'Horas extras habituais, adicional noturno e comissões refletem no DSR. O cálculo usual divide o total do mês pelos dias úteis e multiplica pelos dias de repouso. Com dois dias de repouso por semana, o número de dias de repouso no mês aumenta, e o cálculo da folha precisa acompanhar.'])],
  faq=[('Os dois dias de folga precisam ser seguidos?', 'A Constituição fala em dois dias de repouso semanal, sem dizer que precisam ser seguidos. Uma das folgas deve ser de preferência no domingo. Confira a convenção da categoria, que pode trazer regra própria.')],
  fontes=[('Constituição Federal, art. 7º, XV', CF), ('Emenda Constitucional 141/2026', EC141), ('Lei 605/1949', L605), ('Lei 10.101/2000, art. 6º', L10101)],
  tags='dsr descanso semanal remunerado folga domingo repouso dois dias 24 horas reflexo', cta='escala')

A('feriados', 'Feriados no comércio: Portaria 1.316/2026 e pagamento em dobro', 'Jornada e ponto',
  'Lei 605/1949, art. 9º; Lei 10.101/2000, art. 6º-A; Portaria MTE 1.316/2026',
  'O comércio em geral só trabalha em feriado com autorização em convenção coletiva e respeitando a lei municipal. Feriado trabalhado sem folga é pago em dobro.',
  'Trabalhar em feriado no comércio exige autorização em convenção coletiva e respeito à lei municipal. Quem trabalha no feriado sem ganhar outro dia de folga recebe o dia em dobro.',
  ['Feriado trabalhado sem folga compensatória: pagamento em dobro (Lei 605/1949, art. 9º).', 'Comércio em geral: só com convenção coletiva e lei municipal (Lei 10.101/2000, art. 6º-A).',
   'A Portaria MTE 1.316/2026, publicada em 22/07/2026, reforçou essa exigência.', 'Algumas atividades têm autorização permanente, como farmácias, padarias, postos, hotéis, bares e restaurantes.'],
  [('O que diz a lei', [
      'O art. 6º-A da Lei 10.101/2000 permite o trabalho em feriados nas atividades do comércio em geral desde que autorizado em convenção coletiva de trabalho e observada a legislação municipal.',
      'O art. 9º da Lei 605/1949 diz que, nas atividades em que não é possível suspender o trabalho em feriado, a remuneração é paga em dobro, salvo se a empresa der outro dia de folga.']),
   ('O que fez a Portaria 1.316/2026', [
      'Segundo o Ministério do Trabalho, a Portaria 1.316/2026 regulamentou o trabalho no comércio durante os feriados: o comércio em geral precisa de autorização em convenção coletiva, e onde não houver sindicato a negociação pode ser feita pela federação ou confederação. A lei municipal continua valendo.',
      'A portaria mantém uma lista de atividades com autorização permanente, entre elas panificação, farmácias, floriculturas, barbearias e salões, postos de combustíveis, revenda de gás, locadoras, hotéis, restaurantes, bares, casas de diversão, feiras livres, lavanderias e funerárias. Confira na portaria se a sua atividade está na lista.',
      'A regra para domingos não mudou: continua a da [[trabalho-aos-domingos-no-comercio|Lei 10.101, art. 6º]].']),
   ('Antes de escalar alguém num feriado', [
      '- Confira se a convenção coletiva da sua categoria autoriza e em quais condições.',
      '- Veja a lei do município sobre o funcionamento do comércio.',
      '- Defina se o funcionário terá folga em outro dia ou receberá o dia em dobro.',
      '- Registre tudo no ponto.'])],
  faq=[('Feriado municipal segue a mesma regra?', 'Sim. A Lei 605/1949 trata dos feriados civis e religiosos, incluindo os municipais declarados em lei. A exigência de convenção para o comércio vale para feriados em geral.'),
       ('Dia do Comerciário é feriado?', 'Não por si só. A Lei 12.790/2013 instituiu o Dia do Comerciário em 30 de outubro, mas não o tornou feriado. Algumas convenções coletivas e leis municipais dão folga nesse dia.')],
  fontes=[('Lei 10.101/2000, art. 6º-A', L10101), ('Lei 605/1949, art. 9º', L605), ('MTE: portaria regulamenta o trabalho no comércio nos feriados', FERIADOS_MTE)],
  tags='feriado trabalhar feriado comercio portaria 1316 3665 convencao coletiva dobro folga compensatoria', cta='escala')

A('adicional-noturno', 'Adicional noturno: 20% e hora de 52 minutos e 30 segundos', 'Jornada e ponto',
  'CF, art. 7º, IX; CLT, art. 73', 'Trabalho urbano das 22h às 5h tem adicional mínimo de 20% e hora noturna reduzida. Veja o cálculo com a nova jornada.',
  'No trabalho urbano, o período das 22h às 5h é noturno. Cada hora nesse horário vale pelo menos 20% a mais, e a hora é mais curta: 52 minutos e 30 segundos contam como uma hora.',
  ['Horário noturno urbano: das 22h às 5h (CLT, art. 73, § 2º).', 'Adicional mínimo de 20% sobre a hora diurna.', 'Hora noturna reduzida de 52min30s (art. 73, § 1º).',
   'Horas depois das 5h, quando a jornada foi toda à noite, continuam noturnas (art. 73, § 5º).'],
  [('O que diz a lei', [
      'A Constituição garante remuneração do trabalho noturno superior à do diurno (art. 7º, IX). O art. 73 da CLT fixa o adicional de pelo menos 20%, a hora reduzida de 52 minutos e 30 segundos e o horário das 22h às 5h. Pelo § 5º, a regra vale também para a prorrogação da jornada noturna.']),
   ('Exemplo de cálculo', [
      'Funcionário com salário de R$ 2.100 e 42 horas semanais: hora diurna de R$ 10,00 (2.100 ÷ 210). A hora noturna vale R$ 12,00.',
      'Das 22h às 5h há 7 horas de relógio, que valem 8 horas noturnas por causa da hora reduzida.']),
   ('Cuidados', ['- Confira se a convenção coletiva prevê percentual maior.', '- O adicional noturno habitual reflete em férias, 13º, DSR e FGTS.', '- Respeite o [[intervalo-entre-jornadas-interjornada|descanso de 11 horas]] antes do próximo turno.'])],
  fontes=[('CLT, art. 73', clt('73')), ('Constituição Federal, art. 7º, IX', CF)],
  tags='adicional noturno 20% 22h 5h hora reduzida 52 minutos noite', cta='ponto')

A('registro-de-ponto', 'Registro de ponto e ponto eletrônico (Portaria 671/2021)', 'Jornada e ponto',
  'CLT, art. 74, §§ 2º e 4º; Portaria MTP 671/2021', 'Ponto obrigatório para mais de 20 empregados por estabelecimento. Veja os tipos de ponto eletrônico, o ponto por exceção e os arquivos AFD e AEJ.',
  'O controle de entrada e saída é obrigatório nos estabelecimentos com mais de 20 empregados. O ponto pode ser manual, mecânico ou eletrônico, e o eletrônico segue as regras da Portaria 671/2021.',
  ['Obrigatório para estabelecimentos com mais de 20 empregados (CLT, art. 74, § 2º).', 'Ponto por exceção é permitido por acordo individual escrito, acordo ou convenção coletiva (§ 4º).',
   'Ponto eletrônico: REP-C (relógio), REP-A (alternativo, com acordo coletivo) e REP-P (programa).', 'O sistema deve gerar o AFD e o AEJ para a fiscalização.'],
  [('O que diz a CLT', [
      'O art. 74, § 2º, obriga a anotação da hora de entrada e saída nos estabelecimentos com mais de 20 trabalhadores, em registro manual, mecânico ou eletrônico, conforme instruções do Ministério do Trabalho. O § 4º permite o registro de ponto por exceção à jornada regular, por acordo individual escrito, convenção ou acordo coletivo.',
      'Pelo art. 8º da EC 141/2026, empregados com diploma de nível superior e salário de pelo menos duas vezes e meia o teto do INSS ficam fora do controle de jornada, salvo se a empresa mantiver o controle ou se a convenção previr.']),
   ('Os tipos de ponto eletrônico', [
      'A Portaria MTP 671/2021 define três tipos de registrador eletrônico de ponto:',
      '- **REP-C:** o relógio de ponto convencional, com certificado.',
      '- **REP-A:** sistema alternativo, que só pode ser usado se autorizado em acordo ou convenção coletiva.',
      '- **REP-P:** programa (software) de ponto, inclusive por celular, registrado no INPI e com atestado técnico.',
      'Em qualquer caso, o empregado deve ter acesso ao comprovante de cada marcação, e o sistema precisa gerar o AFD (arquivo fonte de dados) e o AEJ (arquivo eletrônico de jornada).']),
   ('Boas práticas', ['- Não altere marcações sem registro do motivo e da ciência do funcionário.', '- Guarde os registros pelo prazo da [[prescricao-trabalhista|prescrição]].', '- Na loja com menos de 21 funcionários o ponto não é obrigatório, mas é a melhor prova em caso de processo.'])],
  faq=[('Ponto pelo celular é válido?', 'Sim, como REP-P, desde que o programa cumpra a Portaria 671/2021: registro no INPI, atestado técnico e emissão de comprovante e dos arquivos AFD e AEJ.'),
       ('A loja tem 15 funcionários. Precisa de ponto?', 'Não é obrigatório pela CLT, mas a convenção coletiva pode exigir. Sem ponto, a empresa fica sem prova das horas trabalhadas.')],
  fontes=[('CLT, art. 74', clt('74')), ('Emenda Constitucional 141/2026, art. 8º', EC141)],
  tags='ponto eletronico registro de ponto rep-c rep-a rep-p portaria 671 afd aej 20 empregados ponto por excecao celular', cta='ponto')

A('tempo-que-nao-conta-como-jornada', 'Tempo que não conta como jornada', 'Jornada e ponto',
  'CLT, arts. 4º, § 2º, e 58, § 2º', 'Descanso, lanche, estudo e troca de roupa por escolha do funcionário não contam como tempo à disposição. O deslocamento casa-trabalho também não.',
  'Nem todo tempo dentro da loja é jornada. Quando o funcionário fica na empresa por escolha própria, para descansar, lanchar ou estudar, esse tempo não conta como hora trabalhada.',
  ['Não conta quando a permanência é por escolha do empregado (art. 4º, § 2º).', 'Troca de uniforme só não conta se não for obrigatório trocar na empresa.', 'O trajeto de casa até o trabalho não conta como jornada (art. 58, § 2º).'],
  [('O que diz a lei', [
      'O § 2º do art. 4º da CLT lista situações que não são tempo à disposição quando o empregado, por escolha própria, fica na empresa: práticas religiosas, descanso, lazer, estudo, alimentação, atividades de relacionamento social, higiene pessoal e troca de roupa ou uniforme, quando não houver obrigatoriedade de fazer a troca na empresa.',
      'O § 2º do art. 58 diz que o tempo de deslocamento da residência até o posto de trabalho, mesmo em transporte fornecido pela empresa, não é computado na jornada.']),
   ('Atenção', ['- Se a loja exige que o funcionário chegue antes para abrir o caixa ou fique depois para contar o estoque, esse tempo é jornada.', '- Se o uniforme precisa ser trocado na empresa, o tempo de troca conta.'])],
  fontes=[('CLT, art. 4º', clt('4')), ('CLT, art. 58', clt('58'))], tags='tempo a disposicao troca de uniforme lanche deslocamento in itinere chegar antes', cta='ponto')

# ======================================================================
# FÉRIAS
# ======================================================================
A('ferias-direito-e-duracao', 'Férias: direito, duração e desconto por faltas', 'Férias',
  'CLT, arts. 129 e 130', 'A cada 12 meses de trabalho, 30 dias de férias. Faltas sem justificativa reduzem os dias. Veja a tabela.',
  'Depois de cada 12 meses de trabalho, chamados de período aquisitivo, o empregado tem direito a 30 dias corridos de férias, sem prejuízo do salário. Faltas sem justificativa nesse período reduzem os dias.',
  ['30 dias corridos a cada 12 meses de contrato (arts. 129 e 130).', 'Até 5 faltas injustificadas: 30 dias.', 'De 6 a 14 faltas: 24 dias. De 15 a 23: 18 dias. De 24 a 32: 12 dias.', 'Mais de 32 faltas injustificadas: perde o direito naquele período.'],
  [('O que diz a lei', ['O art. 129 garante férias anuais remuneradas. O art. 130 fixa a duração conforme as faltas sem justificativa no período aquisitivo. O § 1º proíbe descontar as faltas diretamente das férias: a redução segue só a tabela.']),
   ('O que não conta como falta', ['O art. 131 lista ausências que não reduzem as férias, como as [[faltas-justificadas-por-lei|faltas justificadas por lei]], a [[licenca-maternidade|licença-maternidade]], o afastamento por acidente de trabalho ou doença com benefício do INSS (com limites do art. 133) e os dias sem trabalho por decisão da empresa. A Lei 15.371/2026 incluiu a [[licenca-paternidade|licença-paternidade]] nessa lista.']),
   ('Próximos passos', ['- Veja [[ferias-quando-conceder-e-fracionar|quando conceder e como dividir]].', '- Veja [[ferias-aviso-e-pagamento|o aviso e o prazo de pagamento]].'])],
  fontes=[('CLT, arts. 129 a 133', clt('129'))], tags='ferias 30 dias periodo aquisitivo faltas reduzem tabela', cta='ferias')

A('ferias-quando-conceder-e-fracionar', 'Férias: quando conceder e como dividir em até 3 períodos', 'Férias',
  'CLT, art. 134', 'As férias são dadas nos 12 meses seguintes ao período aquisitivo e podem ser divididas em até três partes, com o acordo do empregado.',
  'As férias devem ser concedidas nos 12 meses seguintes ao fim do período aquisitivo, o chamado período concessivo. A data é escolhida pela empresa, e a divisão em até três partes depende do acordo do empregado.',
  ['Prazo para conceder: 12 meses após o período aquisitivo (art. 134).', 'Divisão em até 3 períodos, com a concordância do empregado (art. 134, § 1º).', 'Um período com pelo menos 14 dias corridos; os outros com pelo menos 5 dias cada.', 'Proibido começar nos 2 dias antes de feriado ou do repouso semanal (art. 134, § 3º).'],
  [('Regras para dividir', ['O § 1º do art. 134 permite dividir as férias em até três períodos, se o empregado concordar. Um deles não pode ser menor que 14 dias corridos, e os demais não podem ser menores que 5 dias corridos cada.',
      'Exemplos válidos: 14 + 11 + 5, 20 + 10, 15 + 10 + 5.']),
   ('Quando não pode começar', ['O § 3º proíbe que as férias comecem no período de dois dias que antecede feriado ou dia de repouso semanal remunerado. Com dois dias de repouso por semana desde 16/12/2026, confira a escala de cada funcionário antes de marcar o início.']),
   ('Férias coletivas', ['A empresa pode dar férias coletivas a todos ou a setores (arts. 139 a 141). Elas podem ser divididas em dois períodos por ano, nenhum menor que 10 dias, e a empresa comunica o órgão do Ministério do Trabalho e o sindicato com pelo menos 15 dias de antecedência.']),
   ('Se passar do prazo', ['Férias dadas depois do período concessivo são pagas em dobro. Veja [[ferias-em-dobro|férias em dobro]].'])],
  faq=[('Menor de 18 anos pode ter férias divididas?', 'A antiga proibição para menores de 18 e maiores de 50 anos foi revogada pela Reforma Trabalhista de 2017. O estudante menor de 18 anos tem direito de fazer coincidir as férias com as férias escolares (art. 136, § 2º).')],
  fontes=[('CLT, art. 134', clt('134')), ('CLT, arts. 139 a 141 (férias coletivas)', clt('139'))],
  tags='ferias fracionar dividir tres periodos 14 dias 5 dias periodo concessivo ferias coletivas', cta='ferias')

A('ferias-aviso-e-pagamento', 'Férias: aviso com 30 dias e pagamento até 2 dias antes', 'Férias',
  'CLT, arts. 135 e 145; CF, art. 7º, XVII', 'O aviso de férias é dado por escrito com 30 dias de antecedência e o pagamento, com o terço constitucional, até 2 dias antes do início.',
  'A empresa avisa as férias por escrito com pelo menos 30 dias de antecedência e paga o salário das férias com mais um terço até 2 dias antes de o funcionário sair.',
  ['Aviso por escrito com pelo menos 30 dias de antecedência (art. 135).', 'Pagamento até 2 dias antes do início (art. 145).', 'Valor: remuneração das férias + 1/3 (CF, art. 7º, XVII).', 'O atraso gera multa administrativa; a dobra pela Súmula 450 do TST foi derrubada pelo STF (ADPF 501).'],
  [('O que diz a lei', ['O art. 135 exige a comunicação por escrito com antecedência mínima de 30 dias, com recibo do empregado. O art. 145 manda pagar a remuneração das férias, e o abono quando houver, até 2 dias antes do início. A Constituição garante o adicional de um terço.']),
   ('E se pagar atrasado', ['O TST mandava pagar as férias em dobro quando o pagamento atrasava (Súmula 450). Em 2022 o STF declarou essa súmula inconstitucional na ADPF 501. Hoje o atraso continua sendo infração, sujeita a multa administrativa, mas não gera a dobra por si só. A dobra continua valendo quando as férias são dadas fora do [[ferias-em-dobro|período concessivo]].']),
   ('O que entra no cálculo', ['- Salário do mês das férias.', '- Médias de horas extras, adicional noturno e comissões habituais.', '- Um terço sobre tudo isso.', '- Descontos de INSS e imposto de renda, com a [[imposto-de-renda-na-folha-2026|redução de 2026]].'])],
  fontes=[('CLT, art. 135', clt('135')), ('CLT, art. 145', clt('145')), ('Constituição Federal, art. 7º, XVII', CF)],
  tags='aviso de ferias 30 dias pagamento 2 dias antes terco constitucional sumula 450 adpf 501', cta='ferias')

A('ferias-em-dobro', 'Férias em dobro: quando a empresa paga', 'Férias',
  'CLT, art. 137', 'Férias concedidas depois do fim do período concessivo são pagas em dobro nos dias que passaram do prazo.',
  'Se a empresa der as férias depois de terminado o período concessivo, paga em dobro a remuneração dos dias que caíram fora do prazo.',
  ['Dobra quando as férias passam do período concessivo (art. 137).', 'Só os dias fora do prazo são pagos em dobro.', 'O terço constitucional também dobra nesses dias.'],
  [('O que diz a lei', ['O art. 137 determina o pagamento em dobro sempre que as férias forem concedidas após o prazo do art. 134. Se o prazo vencer sem férias, o empregado pode pedir na Justiça que o juiz marque a data (§ 1º).']),
   ('Exemplo', ['Período concessivo termina em 10 de março e as férias de 30 dias começam em 1º de março. Os 10 primeiros dias estão no prazo; os 20 dias seguintes são pagos em dobro.']),
   ('Como evitar', ['- Acompanhe a data-limite de cada funcionário.', '- Marque as férias com antecedência e respeite o [[ferias-aviso-e-pagamento|aviso de 30 dias]].'])],
  fontes=[('CLT, art. 137', clt('137'))], tags='ferias em dobro vencidas periodo concessivo multa', cta='ferias')

A('abono-pecuniario-vender-ferias', 'Abono pecuniário: vender 10 dias de férias', 'Férias',
  'CLT, art. 143', 'O empregado pode converter um terço das férias em dinheiro, pedindo até 15 dias antes do fim do período aquisitivo.',
  'O empregado pode vender um terço das férias, normalmente 10 dias, e receber esses dias em dinheiro. A escolha é dele, desde que peça no prazo.',
  ['Até 1/3 das férias pode virar dinheiro (art. 143).', 'Pedido até 15 dias antes do fim do período aquisitivo (art. 143, § 1º).', 'Fora do prazo, depende de a empresa aceitar.', 'Pago junto com as férias, até 2 dias antes do início (art. 145).'],
  [('O que diz a lei', ['O art. 143 faculta ao empregado converter um terço do período de férias em abono pecuniário, no valor da remuneração desses dias. O requerimento é feito até 15 dias antes do término do período aquisitivo.']),
   ('Como calcular', ['O abono equivale ao valor dos dias vendidos, calculado sobre a remuneração das férias. Exemplo: com salário de R$ 2.100, cada dia vale R$ 70,00, e 10 dias vendidos dão R$ 700,00, mais o terço sobre esses dias. Confira com o contador como lançar o abono na folha.']),
   ('Férias coletivas', ['Nas férias coletivas, a venda depende de acordo coletivo (art. 143, § 2º).'])],
  fontes=[('CLT, art. 143', clt('143'))], tags='vender ferias abono pecuniario 10 dias um terco', cta='ferias')

# ======================================================================
# SALÁRIO E BENEFÍCIOS
# ======================================================================
A('salario-minimo-2027', 'Salário mínimo 2027: R$ 1.743 por mês', 'Salário e benefícios',
  'Decreto 13.219/2026; CF, art. 7º, IV', 'O salário mínimo nacional é de R$ 1.743,00 por mês desde 1º de janeiro de 2027, ou R$ 58,10 por dia e R$ 8,30 por hora (R$ 8,72 a partir de 16/12/2027).',
  'Desde 1º de janeiro de 2027 o salário mínimo nacional é de R$ 1.743,00 por mês. O valor diário é de R$ 58,10. O valor por hora é de R$ 8,30 até 15 de dezembro de 2027 e de R$ 8,72 a partir de 16 de dezembro de 2027, por causa da jornada menor da EC 141/2026.',
  ['R$ 1.743,00 por mês desde 01/01/2027 (Decreto 13.219/2026).', 'R$ 58,10 por dia.', 'R$ 8,30 por hora até 15/12/2027 (divisor 210) e R$ 8,72 a partir de 16/12/2027 (divisor 200).', 'O piso da convenção coletiva ou o piso estadual, se maior, vale para a categoria.', 'A folha de dezembro de 2026 ainda usa o mínimo de 2026; a de janeiro de 2027 já usa o novo.'],
  [('O que diz a norma', ['O Decreto 13.219, de 23 de dezembro de 2026, publicado em edição extra do Diário Oficial, fixou o salário mínimo a partir de 1º de janeiro de 2027 em R$ 1.743,00 por mês e R$ 58,10 por dia (art. 1º, § 1º).',
      'O valor por hora segue os divisores do Decreto 13.173/2026 (art. 1º, § 2º):',
      '- **De 01/01/2027 a 15/12/2027:** R$ 8,30 por hora, com divisor 210 (jornada de 42 horas por semana).',
      '- **A partir de 16/12/2027:** R$ 8,72 por hora, com divisor 200 (jornada de 40 horas por semana).',
      'A Constituição proíbe pagar menos que o mínimo a quem recebe salário fixo (art. 7º, IV e VII).']),
   ('O que a empresa precisa fazer em janeiro', ['- Reajuste para R$ 1.743,00 quem ganha menos que isso com jornada integral, valendo a partir de 01/01/2027.',
      '- Confira os pisos da convenção coletiva: nenhum piso pode ficar abaixo do mínimo.',
      '- Aprendiz e jornada parcial: o salário proporcional usa o valor por hora de R$ 8,30.',
      '- Informe a alteração de salário no eSocial pelo evento S-2206, junto com a folha.',
      '- Feche a folha de dezembro de 2026 com o mínimo antigo: o novo só vale a partir de janeiro.']),
   ('Onde o mínimo entra na folha', ['- [[insalubridade|Insalubridade]]: 10%, 20% ou 40% do salário mínimo, ou seja, R$ 174,30, R$ 348,60 ou R$ 697,20 em 2027.',
      '- **INSS:** a primeira faixa da tabela de contribuição do empregado vai até um salário mínimo, com alíquota de 7,5% (EC 103/2019, art. 28). As outras faixas e o teto de 2027 saem em portaria do governo em janeiro.',
      '- [[jovem-aprendiz|Aprendiz]]: no mínimo o salário mínimo por hora.', '- [[trabalho-intermitente|Intermitente]]: valor da hora não inferior ao do mínimo.']),
   ('Mínimo, piso estadual e piso da categoria', ['- **Salário mínimo nacional:** o menor valor que pode ser pago no país.',
      '- **Piso estadual:** alguns estados têm piso regional maior que o nacional.', '- **Piso da categoria:** a convenção coletiva dos comerciários costuma fixar um piso maior. Pela [[lei-do-comerciario|Lei 12.790/2013]], o piso do comerciário é definido em convenção ou acordo coletivo.',
      'Vale sempre o maior deles. O valor de 2026 está em [[salario-minimo-2026|salário mínimo 2026]].'])],
  faq=[('Por que o valor por hora muda em dezembro de 2027?', 'Porque a jornada normal cai de 42 para 40 horas por semana em 16/12/2027 (EC 141/2026). Com o mesmo salário mensal e menos horas, o divisor passa de 210 para 200 e a hora fica em R$ 8,72.'),
       ('Quem trabalha meio período pode ganhar menos que o mínimo?', 'Pode receber o mínimo proporcional às horas trabalhadas, com base no valor por hora de R$ 8,30 (R$ 8,72 a partir de 16/12/2027), desde que a jornada reduzida esteja no contrato.'),
       ('A folha de dezembro de 2026 já usa o valor novo?', 'Não. O decreto vale a partir de 1º de janeiro de 2027. A folha de dezembro de 2026 e o 13º de 2026 continuam com o mínimo de R$ 1.621,00.')],
  fontes=[('Decreto 13.219/2026', D13219), ('Constituição Federal, art. 7º, IV', CF)],
  tags='salario minimo 2027 1743 1.743 valor dia hora piso reajuste', novo=True, pub=HOJE, cta='folha')

A('salario-minimo-2026', 'Salário mínimo 2026: R$ 1.621 por mês', 'Salário e benefícios',
  'Decreto 12.797/2025; CF, art. 7º, IV', 'O salário mínimo nacional é de R$ 1.621,00 por mês desde 1º de janeiro de 2026, ou R$ 54,04 por dia e R$ 7,37 por hora.',
  'Em 2026 o salário mínimo nacional foi de R$ 1.621,00 por mês, R$ 54,04 por dia e R$ 7,37 por hora. Desde 1º de janeiro de 2027 vale o salário mínimo de 2027, de R$ 1.743,00.',
  ['R$ 1.621,00 por mês desde 01/01/2026 (Decreto 12.797/2025).', 'R$ 54,04 por dia e R$ 7,37 por hora.', 'O piso da convenção coletiva ou o piso estadual, se maior, vale para a categoria.', 'Serve de base para o adicional de insalubridade.'],
  [('Em 2027', ['Desde 01/01/2027 vale o [[salario-minimo-2027|salário mínimo de 2027]], de R$ 1.743,00 por mês, R$ 58,10 por dia e R$ 8,30 por hora.']),
   ('O que diz a norma', ['O Decreto 12.797/2025 fixou o salário mínimo a partir de 1º de janeiro de 2026 em R$ 1.621,00 mensais, R$ 54,04 diários e R$ 7,37 por hora. A Constituição proíbe pagar menos que o mínimo a quem recebe salário fixo (art. 7º, IV e VII).']),
   ('Mínimo, piso estadual e piso da categoria', ['- **Salário mínimo nacional:** o menor valor que pode ser pago no país.',
      '- **Piso estadual:** alguns estados têm piso regional maior que o nacional.', '- **Piso da categoria:** a convenção coletiva dos comerciários costuma fixar um piso maior. Pela [[lei-do-comerciario|Lei 12.790/2013]], o piso do comerciário é definido em convenção ou acordo coletivo.',
      'Vale sempre o maior deles.']),
   ('Onde o mínimo entra na folha', ['- [[insalubridade|Insalubridade]]: 10%, 20% ou 40% do salário mínimo, ou seja, R$ 162,10, R$ 324,20 ou R$ 648,40 em 2026.', '- [[jovem-aprendiz|Aprendiz]]: no mínimo o salário mínimo por hora.', '- [[trabalho-intermitente|Intermitente]]: valor da hora não inferior ao do mínimo.'])],
  faq=[('Quem trabalha meio período pode ganhar menos que o mínimo?', 'Pode receber o mínimo proporcional às horas trabalhadas, com base no valor por hora de R$ 7,37, desde que a jornada reduzida esteja no contrato.')],
  fontes=[('Decreto 12.797/2025', D12797), ('Constituição Federal, art. 7º, IV', CF)],
  tags='salario minimo 2026 1621 1.621 valor dia hora piso', pub='2026-12-15', cta='folha')

A('imposto-de-renda-na-folha-2026', 'Imposto de renda na folha 2026: isenção até R$ 5 mil', 'Salário e benefícios',
  'Lei 15.270/2025; Lei 9.250/1995, art. 3º-A', 'Desde janeiro de 2026, quem ganha até R$ 5.000 por mês não tem imposto de renda retido. Entre R$ 5.000,01 e R$ 7.350 há redução parcial.',
  'A Lei 15.270/2025 criou uma redução no imposto de renda retido na fonte que zera o imposto de quem tem rendimento tributável de até R$ 5.000 por mês, a partir de 1º de janeiro de 2026.',
  ['Até R$ 5.000 por mês: redução de até R$ 312,89, que zera o imposto retido.', 'De R$ 5.000,01 a R$ 7.350: redução de R$ 978,62 menos 0,133145 vezes o rendimento.', 'Acima de R$ 7.350: sem redução, vale a tabela normal.', 'A redução também vale para o 13º salário.'],
  [('Como funciona', ['A lei incluiu o art. 3º-A na Lei 9.250/1995. Primeiro se calcula o imposto pela tabela mensal normal; depois se aplica a redução:',
      '- **Rendimento tributável até R$ 5.000:** redução de até R$ 312,89, o suficiente para zerar o imposto.',
      '- **De R$ 5.000,01 até R$ 7.350:** redução = R$ 978,62 − (0,133145 × rendimento tributável).',
      '- **Acima de R$ 7.350:** nenhuma redução.']),
   ('Exemplo', ['Rendimento tributável de R$ 6.000: redução de R$ 978,62 − (0,133145 × 6.000) = R$ 978,62 − R$ 798,87 = R$ 179,75. O imposto calculado pela tabela é diminuído em R$ 179,75.']),
   ('O que a loja precisa conferir', ['- Se o sistema de folha aplica a redução desde a folha de janeiro de 2026.', '- O 13º salário e as férias também usam a redução.', '- O rendimento tributável já desconta o INSS e as deduções permitidas.'])],
  fontes=[('Lei 15.270/2025', L15270)], tags='imposto de renda irrf isencao 5 mil 5000 7350 reducao 2026 folha desconto', novo=True, pub=HOJE, cta='folha')

A('13-salario', '13º salário: parcelas, prazos e cálculo', 'Salário e benefícios',
  'Lei 4.090/1962; Lei 4.749/1965', 'A 1ª parcela do 13º é paga entre fevereiro e 30 de novembro e a 2ª até 20 de dezembro. Veja como calcular e os descontos.',
  'O 13º salário vale um doze avos da remuneração de dezembro por mês trabalhado no ano. É pago em duas parcelas: a primeira entre fevereiro e novembro e a segunda até 20 de dezembro.',
  ['1/12 por mês trabalhado; 15 dias ou mais no mês contam como mês inteiro (Lei 4.090/1962, art. 1º).', '1ª parcela: entre fevereiro e 30 de novembro, metade do salário do mês anterior (Lei 4.749/1965, art. 2º).',
   'A 1ª parcela pode ir junto com as férias, se o empregado pedir em janeiro.', '2ª parcela: até 20 de dezembro, com desconto de INSS e IR (Lei 4.749/1965, art. 1º).'],
  [('Primeira parcela', ['Pelo art. 2º da Lei 4.749/1965, entre fevereiro e novembro a empresa paga, como adiantamento, metade do salário recebido pelo empregado no mês anterior. Não precisa ser no mesmo mês para todos. Se o empregado pedir no mês de janeiro, a primeira parcela vai junto com as férias.']),
   ('Segunda parcela', ['Até 20 de dezembro a empresa paga o restante, calculado sobre a remuneração de dezembro, descontado o adiantamento. É nessa parcela que entram os descontos de INSS e imposto de renda, com a [[imposto-de-renda-na-folha-2026|redução de 2026]].']),
   ('Exemplo', ['Funcionário admitido em 10 de março de 2026 com salário de R$ 2.400: trabalhou março (mais de 15 dias) até dezembro, 10 meses. O 13º é de R$ 2.000 (2.400 ÷ 12 × 10).']),
   ('Na rescisão', ['Na dispensa sem justa causa, no pedido de demissão e no fim de contrato, o empregado recebe o 13º proporcional. Na [[justa-causa|justa causa]], não.'])],
  faq=[('Horas extras entram no 13º?', 'Sim. As médias de horas extras, adicional noturno e comissões habituais entram no cálculo.'),
       ('Posso pagar o 13º em parcela única em dezembro?', 'Não. A lei exige a primeira parcela até 30 de novembro. Pagar tudo até 30 de novembro é permitido.')],
  fontes=[('Lei 4.749/1965', L4749), ('Lei 4.090/1962', L4090)], tags='13 decimo terceiro primeira parcela segunda parcela 20 de dezembro 30 de novembro gratificacao natalina', cta='folha')

A('pagamento-do-salario', 'Pagamento do salário: até o 5º dia útil', 'Salário e benefícios',
  'CLT, arts. 459 e 464', 'O salário mensal é pago até o 5º dia útil do mês seguinte, com recibo ou comprovante de depósito.',
  'Quem recebe por mês deve ter o salário pago até o quinto dia útil do mês seguinte ao trabalhado, com recibo assinado ou depósito em conta.',
  ['Salário mensal: até o 5º dia útil do mês seguinte (art. 459, § 1º).', 'O pagamento precisa de recibo ou comprovante de depósito (art. 464).', 'Atraso de salário pode levar à [[rescisao-indireta|rescisão indireta]].'],
  [('O que diz a lei', ['O art. 459 da CLT proíbe estipular o pagamento por período maior que um mês, salvo comissões e gratificações. O § 1º manda pagar até o quinto dia útil do mês seguinte. O art. 464 exige recibo assinado pelo empregado; o comprovante de depósito em conta aberta para esse fim vale como recibo.']),
   ('Adiantamento (vale)', ['A lei não obriga o adiantamento quinzenal, mas muitas convenções coletivas obrigam. Se a convenção prevê, a empresa precisa pagar na data combinada.']),
   ('Holerite', ['O recibo deve discriminar cada verba e cada desconto. Holerite com tudo somado numa linha só pode ser questionado na Justiça.'])],
  fontes=[('CLT, art. 459', clt('459')), ('CLT, art. 464', clt('464'))], tags='pagamento salario quinto dia util atraso holerite recibo vale adiantamento', cta='folha')

A('descontos-no-salario', 'Descontos no salário: o que a empresa pode descontar', 'Salário e benefícios',
  'CLT, art. 462', 'Só valem descontos previstos em lei, em contrato coletivo ou adiantamentos. Dano causado pelo funcionário só com acordo ou dolo.',
  'A empresa só pode descontar do salário o que a lei, a convenção coletiva ou um adiantamento permite. Desconto por prejuízo causado pelo funcionário tem regras próprias.',
  ['Permitidos: adiantamentos, descontos previstos em lei e em contrato coletivo (art. 462).', 'Dano causado por culpa: só se houver acordo prévio no contrato (§ 1º).', 'Dano causado de propósito (dolo): pode descontar.', 'Exemplos legais: INSS, IR, vale-transporte até 6%, pensão alimentícia e consignado.'],
  [('O que diz a lei', ['O art. 462 proíbe descontos nos salários, salvo adiantamentos, dispositivos de lei ou de contrato coletivo. O § 1º permite descontar dano causado pelo empregado se isso foi acordado ou se houve dolo.']),
   ('Descontos comuns', ['- INSS e [[imposto-de-renda-na-folha-2026|imposto de renda]].', '- [[vale-transporte|Vale-transporte]], até 6% do salário básico.', '- Pensão alimentícia determinada pela Justiça.', '- [[consignado-do-trabalhador|Empréstimo consignado]] contratado pelo funcionário.', '- Faltas sem justificativa e o DSR da semana.', '- Benefícios com coparticipação autorizada por escrito.']),
   ('Cuidados', ['- Quebra de caixa e diferença de estoque só podem ser descontadas com previsão no contrato ou na convenção.', '- Guarde a autorização assinada para descontos como plano de saúde e convênios.'])],
  fontes=[('CLT, art. 462', clt('462'))], tags='desconto salario quebra de caixa dano prejuizo avaria autorizacao', cta='folha')

A('equiparacao-salarial', 'Equiparação salarial: mesma função, mesmo salário', 'Salário e benefícios',
  'CLT, art. 461', 'Quem faz o mesmo trabalho, com o mesmo valor, no mesmo estabelecimento, tem direito ao mesmo salário. Veja os requisitos e as multas da Lei 14.611/2023.',
  'Funcionários que fazem a mesma função, com o mesmo valor de trabalho, para a mesma empresa e no mesmo estabelecimento, devem receber o mesmo salário, sem distinção de sexo, etnia, nacionalidade ou idade.',
  ['Mesma função, trabalho de igual valor, mesmo empregador e mesmo estabelecimento (art. 461).', 'Diferença de até 4 anos de casa e até 2 anos na função.', 'Plano de cargos e salários afasta a regra (§ 2º).', 'Discriminação por sexo ou etnia gera multa de 10 vezes o novo salário (§ 7º).'],
  [('Requisitos', ['O art. 461 exige trabalho de igual valor: mesma produtividade e mesma perfeição técnica, entre pessoas cuja diferença de tempo de serviço para o mesmo empregador não passe de 4 anos e a diferença de tempo na função não passe de 2 anos.',
      'Quadro de carreira ou plano de cargos e salários, por norma interna ou negociação coletiva, afasta a equiparação, sem precisar de homologação (§ 2º).']),
   ('Discriminação', ['A Lei 14.611/2023 mudou o § 6º e criou o § 7º do art. 461. Se a diferença for por sexo, raça, etnia, origem ou idade, além das diferenças salariais o empregado pode pedir indenização por danos morais, e a empresa paga multa de 10 vezes o valor do novo salário devido, elevada ao dobro na reincidência. Veja [[igualdade-salarial-entre-homens-e-mulheres|igualdade salarial]].'])],
  fontes=[('CLT, art. 461', clt('461')), ('Lei 14.611/2023', L14611)], tags='equiparacao salarial mesma funcao paradigma plano de cargos discriminacao', cta='folha')

A('igualdade-salarial-entre-homens-e-mulheres', 'Igualdade salarial entre homens e mulheres: Lei 14.611/2023', 'Salário e benefícios',
  'Lei 14.611/2023; CLT, art. 461, §§ 6º e 7º', 'Salário diferente para homem e mulher na mesma função dá multa de 10 vezes o novo salário. Empresas com 100 ou mais funcionários publicam relatório semestral.',
  'A Lei 14.611/2023 tornou obrigatória a igualdade salarial e de critérios de remuneração entre mulheres e homens que fazem trabalho de igual valor ou exercem a mesma função, com multas maiores e regras de transparência.',
  ['Diferença por sexo, raça, etnia, origem ou idade: multa de 10 vezes o novo salário, em dobro na reincidência.', 'Indenização por danos morais pode ser pedida além das diferenças.', 'Empresas com 100 ou mais empregados publicam relatório de transparência salarial a cada semestre.', 'Sem relatório: multa de até 3% da folha, limitada a 100 salários mínimos.'],
  [('O que a lei mudou', ['A lei alterou o art. 461 da CLT: o § 6º garante as diferenças e a indenização por danos morais, e o § 7º criou a multa de 10 vezes o valor do novo salário devido pelo empregador ao empregado discriminado, elevada ao dobro em caso de reincidência.']),
   ('Relatório de transparência', ['Pelo art. 5º da lei, empresas com 100 ou mais empregados devem publicar semestralmente relatórios de transparência salarial e de critérios remuneratórios, com dados anonimizados. Se houver desigualdade, a empresa apresenta plano de ação com metas e prazos, com participação do sindicato e de representantes dos empregados. O descumprimento gera multa de até 3% da folha de salários, limitada a 100 salários mínimos.']),
   ('Para a loja pequena', ['Mesmo abaixo de 100 funcionários, a regra de salário igual vale para todos. Tenha critérios claros e por escrito para salário, comissão e promoção.'])],
  fontes=[('Lei 14.611/2023', L14611), ('CLT, art. 461', clt('461'))], tags='igualdade salarial homens mulheres 14611 relatorio transparencia salarial multa 3% 100 empregados', novo=True, pub=HOJE, cta='folha')

A('consignado-do-trabalhador', 'Consignado do trabalhador (crédito do trabalhador): o que a empresa faz', 'Salário e benefícios',
  'Lei 15.179/2025', 'O empregado contrata o consignado pelas plataformas digitais do governo e a empresa desconta as parcelas na folha e repassa no prazo, inclusive na rescisão.',
  'Com a Lei 15.179/2025, o empregado com carteira contrata o empréstimo consignado por plataformas digitais do governo, que usam os dados do eSocial. A empresa não escolhe o banco: ela desconta as parcelas na folha e faz o repasse.',
  ['A contratação é feita pelo empregado em plataforma digital pública, com dados do eSocial.', 'A empresa é obrigada a descontar as parcelas na folha e repassar.', 'Na rescisão, as parcelas também são descontadas, dentro dos limites da lei.', 'Valor descontado e não repassado gera Termo de Débito Salarial e multa de 30%.'],
  [('O papel da empresa', ['Pela Lei 15.179/2025, o empregador deve prestar informações corretas, descontar as parcelas indicadas e repassar os valores no prazo. A empresa responde pelos descontos feitos e não repassados.']),
   ('Se não repassar', ['A lei prevê que o valor retido e não repassado seja cobrado por Termo de Débito Salarial, com multa de 30%, e o empregador responde pelo valor.']),
   ('Troca de emprego', ['Quando o empregado muda de emprego, os descontos passam a ser feitos no novo vínculo, pelo eSocial.']),
   ('Boas práticas', ['- Confira todo mês os descontos indicados no eSocial antes de fechar a folha.', '- Mostre o desconto em linha própria no holerite.', '- Na rescisão, verifique o saldo devedor antes de pagar.'])],
  fontes=[('Lei 15.179/2025', L15179)], tags='consignado credito do trabalhador emprestimo folha desconto esocial 15179', novo=True, pub=HOJE, cta='folha')

A('vale-transporte', 'Vale-transporte: desconto de até 6%', 'Salário e benefícios',
  'Lei 7.418/1985, art. 4º', 'A empresa antecipa o vale-transporte e desconta até 6% do salário básico. O que passar disso é custo da empresa.',
  'O vale-transporte cobre a ida e a volta entre casa e trabalho em transporte público. A empresa paga antecipado e pode descontar até 6% do salário básico do empregado.',
  ['Para o deslocamento casa-trabalho-casa em transporte público.', 'Desconto máximo: 6% do salário básico (Lei 7.418/1985, art. 4º).', 'O que passar dos 6% é custo da empresa.', 'O empregado pode recusar por escrito.'],
  [('O que diz a lei', ['O art. 4º da Lei 7.418/1985 diz que o empregador participa dos gastos de deslocamento do trabalhador com a ajuda de custo equivalente à parcela que exceder 6% do salário básico.']),
   ('Exemplo', ['Salário básico de R$ 2.000 e gasto de R$ 220 por mês com ônibus: o desconto máximo é de R$ 120 (6%) e a empresa arca com R$ 100. Se o gasto fosse de R$ 100, o desconto seria de R$ 100.']),
   ('Cuidados', ['- Peça a declaração do endereço e das linhas usadas e atualize quando mudar.', '- O desconto é sobre o salário básico, sem horas extras e adicionais.', '- Dias de falta e de férias não precisam de vale.'])],
  fontes=[('Lei 7.418/1985', L7418)], tags='vale transporte 6% desconto onibus passagem', cta='folha')

A('gorjetas', 'Gorjetas e taxa de serviço', 'Salário e benefícios',
  'CLT, art. 457, §§ 3º a 11', 'A gorjeta, inclusive a taxa de serviço da nota, é dos empregados. Veja a retenção permitida e a anotação na carteira.',
  'Gorjeta não é receita da empresa: pertence aos empregados, seja a dada pelo cliente, seja a taxa de serviço cobrada na nota. A lei permite reter uma parte para cobrir encargos.',
  ['A gorjeta pertence aos empregados (art. 457, § 3º).', 'Critérios de rateio definidos em convenção coletiva ou, sem ela, em assembleia.', 'Retenção de até 20% (empresa do Simples) ou 33% (demais) para encargos.', 'A média das gorjetas é anotada na carteira.'],
  [('O que diz a lei', ['A Lei 13.419/2017 incluiu no art. 457 da CLT os §§ 3º a 11. A gorjeta é a importância dada pelo cliente ao empregado e também o valor cobrado pela empresa como serviço ou adicional, destinado à distribuição aos empregados.',
      'A empresa pode reter até 20% se estiver em regime de tributação diferenciado (como o Simples) ou até 33% nos demais casos, para custear os encargos sociais e trabalhistas, e precisa anotar na carteira e no holerite o salário fixo e a média das gorjetas dos últimos 12 meses.']),
   ('Boas práticas', ['- Tenha regra escrita de rateio.', '- Mostre no holerite o valor de gorjeta de cada mês.', '- As gorjetas entram no cálculo de férias, 13º e FGTS.'])],
  fontes=[('CLT, art. 457', clt('457'))], tags='gorjeta taxa de servico 10% rateio restaurante bar', cta='folha')

# ======================================================================
# DESLIGAMENTO
# ======================================================================
A('rescisao-sem-justa-causa-verbas', 'Dispensa sem justa causa: verbas da rescisão', 'Desligamento',
  'CLT, arts. 477 e 487; Lei 8.036/1990, art. 18; Lei 4.090/1962', 'Na dispensa sem justa causa o empregado recebe saldo de salário, aviso prévio, 13º e férias proporcionais, multa de 40% do FGTS e pode sacar o fundo.',
  'Quando a empresa dispensa o funcionário sem justa causa, ela paga todas as verbas da rescisão em até 10 dias, deposita a multa de 40% do FGTS e libera o saque do fundo e o seguro-desemprego.',
  ['Saldo de salário dos dias trabalhados no mês.', 'Aviso prévio de 30 dias mais 3 por ano de casa, até 90 (trabalhado ou indenizado).', '13º proporcional e férias vencidas e proporcionais, com um terço.', 'Multa de 40% sobre o FGTS do contrato, saque do FGTS e guias do seguro-desemprego.'],
  [('As verbas, uma a uma', ['- **Saldo de salário:** dias trabalhados no mês da saída.',
      '- **[[aviso-previo|Aviso prévio]]:** 30 dias mais 3 por ano completo, até 90. Se indenizado, conta como tempo de serviço para 13º e férias.',
      '- **[[13-salario|13º proporcional]]:** 1/12 por mês, contando a projeção do aviso.',
      '- **Férias:** vencidas (se houver) e proporcionais, sempre com um terço.',
      '- **[[fgts-deposito-e-multa-de-40|FGTS]]:** depósito do mês da rescisão e do aviso indenizado, mais a multa de 40% sobre o saldo do contrato.',
      '- **[[seguro-desemprego|Seguro-desemprego]]:** a empresa informa a dispensa no eSocial para o empregado pedir o benefício.']),
   ('Prazo e documentos', ['O pagamento e a entrega dos documentos são feitos em até 10 dias contados do fim do contrato (art. 477, § 6º). O atraso gera multa de um salário a favor do empregado (§ 8º). Veja o [[prazo-para-pagar-a-rescisao|prazo da rescisão]].']),
   ('Antes de dispensar', ['- Verifique se o funcionário tem [[estabilidade-da-gestante|estabilidade]] ([[estabilidade-por-acidente-de-trabalho|acidente]], [[cipa-estabilidade|CIPA]], gestante, [[licenca-paternidade|pai a partir de 2027]]).', '- Faça o [[exames-ocupacionais-aso|exame demissional]] quando exigido.', '- Desconte o [[consignado-do-trabalhador|consignado]], se houver.'])],
  faq=[('Quem tem menos de 1 ano de casa recebe férias?', 'Sim, recebe férias proporcionais com um terço, na proporção de 1/12 por mês trabalhado, na dispensa sem justa causa.')],
  fontes=[('CLT, art. 477', clt('477')), ('CLT, art. 487', clt('487')), ('Lei 8.036/1990, art. 18', L8036)],
  tags='rescisao demissao sem justa causa verbas rescisorias calcular trct o que recebe', novo=True, pub=HOJE, cta='rescisao')

A('pedido-de-demissao', 'Pedido de demissão: o que o funcionário recebe e o aviso', 'Desligamento',
  'CLT, arts. 477 e 487, § 2º; Lei 4.090/1962', 'Quem pede demissão recebe saldo, 13º e férias proporcionais, mas não saca o FGTS nem recebe a multa de 40% e o seguro-desemprego.',
  'Quando o funcionário pede demissão, ele cumpre o aviso prévio de 30 dias ou tem o valor descontado. Recebe saldo de salário, 13º e férias, mas não saca o FGTS nem recebe seguro-desemprego.',
  ['Recebe: saldo de salário, 13º proporcional, férias vencidas e proporcionais com um terço.', 'Não recebe: multa de 40%, saque do FGTS e seguro-desemprego.', 'Aviso de 30 dias: se não cumprir, a empresa pode descontar (art. 487, § 2º).', 'A empresa pode dispensar o cumprimento do aviso.'],
  [('O aviso prévio no pedido de demissão', ['O § 2º do art. 487 permite à empresa descontar os salários do período de aviso se o empregado não cumprir. O aviso proporcional da Lei 12.506/2011 (3 dias por ano) é entendido pela Justiça do Trabalho como direito do empregado; no pedido de demissão, o aviso do empregado é de 30 dias.']),
   ('Documentos', ['Peça o pedido por escrito, assinado. A rescisão é paga em até [[prazo-para-pagar-a-rescisao|10 dias]] e informada no eSocial.']),
   ('Gestante que pede demissão', ['A empregada gestante pode pedir demissão, mas a renúncia à [[estabilidade-da-gestante|estabilidade]] é questionada com frequência na Justiça. Registre o pedido com cuidado e, se possível, com assistência do sindicato.'])],
  fontes=[('CLT, art. 487', clt('487')), ('CLT, art. 477', clt('477')), ('Lei 12.506/2011', L12506)],
  tags='pedido de demissao pedir demissao aviso desconto o que recebe fgts', novo=True, pub=HOJE, cta='rescisao')

A('aviso-previo', 'Aviso prévio proporcional: 30 a 90 dias', 'Desligamento',
  'CF, art. 7º, XXI; CLT, arts. 487 e 488; Lei 12.506/2011', 'Aviso prévio de 30 dias mais 3 por ano completo de empresa, até 90. No aviso trabalhado, 2 horas a menos por dia ou 7 dias corridos de folga.',
  'O aviso prévio é de no mínimo 30 dias, com mais 3 dias por ano completo de empresa, até o limite de 90 dias. Pode ser trabalhado ou indenizado.',
  ['Base de 30 dias para até 1 ano de casa (Lei 12.506/2011).', 'Mais 3 dias por ano completo, até somar 90 dias.', 'Aviso trabalhado dado pela empresa: 2 horas a menos por dia ou 7 dias corridos sem trabalho (art. 488).', 'Aviso indenizado conta como tempo de serviço (art. 487, § 1º).'],
  [('A tabela', ['- Até 1 ano completo: 30 dias.', '- 1 ano: 33 dias. 2 anos: 36 dias. 5 anos: 45 dias. 10 anos: 60 dias.', '- 20 anos ou mais: 90 dias.']),
   ('Aviso trabalhado', ['O art. 488 garante a redução de 2 horas diárias durante o aviso dado pela empresa, sem prejuízo do salário. O parágrafo único permite trocar pela falta de 7 dias corridos. A escolha é do empregado.']),
   ('Aviso indenizado', ['Se a empresa dispensa o cumprimento, paga o valor do aviso, e o período integra o tempo de serviço (art. 487, § 1º), refletindo no 13º, nas férias e no FGTS.']),
   ('Pedido de demissão', ['Quando quem sai é o empregado, o aviso é de 30 dias. Veja [[pedido-de-demissao|pedido de demissão]].'])],
  fontes=[('Lei 12.506/2011', L12506), ('CLT, art. 487', clt('487')), ('CLT, art. 488', clt('488'))],
  tags='aviso previo proporcional 30 dias 90 dias 3 dias por ano trabalhado indenizado 2 horas 7 dias', cta='rescisao')

A('prazo-para-pagar-a-rescisao', 'Prazo para pagar a rescisão: 10 dias', 'Desligamento',
  'CLT, art. 477, §§ 6º e 8º', 'Verbas da rescisão e documentos em até 10 dias do fim do contrato, em qualquer tipo de saída. Atraso gera multa de um salário.',
  'Em qualquer tipo de desligamento, a empresa tem até 10 dias, contados do fim do contrato, para pagar as verbas e entregar os documentos ao empregado.',
  ['Prazo único de 10 dias corridos do fim do contrato (art. 477, § 6º).', 'Vale para aviso trabalhado, indenizado, pedido de demissão e justa causa.', 'Atraso: multa de um salário para o empregado (art. 477, § 8º).', 'Não existe mais homologação obrigatória no sindicato.'],
  [('O que diz a lei', ['O § 6º do art. 477 manda entregar os documentos que comprovam a comunicação da extinção aos órgãos competentes e pagar os valores da rescisão até 10 dias contados a partir do término do contrato. O § 8º prevê multa em favor do empregado no valor do seu salário, salvo se ele deu causa ao atraso.']),
   ('O que entregar', ['- Termo de rescisão (TRCT) e comprovante de pagamento.', '- Comunicação da dispensa no eSocial, que libera o saque do FGTS e o seguro-desemprego quando cabíveis.', '- Carteira de trabalho digital atualizada pelo eSocial.']),
   ('Como contar', ['O fim do contrato é o último dia trabalhado, no aviso trabalhado, ou o dia da comunicação, no aviso indenizado. Conte 10 dias corridos a partir daí.'])],
  fontes=[('CLT, art. 477', clt('477'))], tags='prazo rescisao 10 dias multa 477 atraso homologacao trct', cta='rescisao')

A('justa-causa', 'Justa causa: os motivos da lei e o que o empregado recebe', 'Desligamento',
  'CLT, art. 482', 'A CLT lista os motivos de justa causa, como desídia, abandono e insubordinação. A punição deve ser imediata e proporcional.',
  'A justa causa é a dispensa por falta grave do empregado. Só valem os motivos listados na lei, e a punição precisa ser imediata, proporcional e bem documentada.',
  ['Motivos só os do art. 482 da CLT.', 'A punição deve vir logo depois da falta e ser proporcional.', 'O empregado recebe só saldo de salário e férias vencidas com um terço.', 'Não recebe aviso, 13º proporcional, multa do FGTS nem seguro-desemprego.'],
  [('Os motivos da lei', ['O art. 482 lista: improbidade (desonestidade); incontinência de conduta ou mau procedimento; negociação habitual concorrente; condenação criminal sem suspensão da pena; desídia (desleixo repetido); embriaguez habitual ou em serviço; violação de segredo da empresa; indisciplina ou insubordinação; abandono de emprego; ato lesivo da honra ou ofensas físicas no serviço; o mesmo contra o empregador ou superiores; prática constante de jogos de azar; e perda da habilitação ou dos requisitos da profissão por conduta dolosa.']),
   ('Como aplicar', ['- Aplique logo depois de saber da falta. Esperar demais pode ser visto como perdão.', '- Faltas leves pedem antes [[advertencia|advertência]] e [[suspensao-disciplinar|suspensão]]; a justa causa vem na repetição.', '- Guarde provas: registros, testemunhas, imagens, advertências anteriores.', '- Não puna duas vezes pela mesma falta.']),
   ('O que é pago', ['Saldo de salário e férias vencidas com um terço. O pagamento segue o prazo de [[prazo-para-pagar-a-rescisao|10 dias]].'])],
  faq=[('Quantas faltas configuram abandono de emprego?', 'A lei não fixa o número. A Justiça do Trabalho costuma considerar 30 dias de faltas seguidas sem justificativa, além da intenção de não voltar. Envie uma convocação por escrito antes de aplicar.')],
  fontes=[('CLT, art. 482', clt('482'))], tags='justa causa demissao motivos desidia abandono insubordinacao improbidade', cta='rescisao')

A('rescisao-indireta', 'Rescisão indireta: a justa causa do empregador', 'Desligamento',
  'CLT, art. 483', 'O empregado pode romper o contrato e receber como se fosse dispensado quando a empresa comete falta grave, como atrasar salários.',
  'A rescisão indireta acontece quando a empresa comete uma falta grave e o empregado pede o fim do contrato na Justiça, recebendo as mesmas verbas da dispensa sem justa causa.',
  ['Motivos listados no art. 483 da CLT.', 'Exemplos: exigir serviço além das forças, rigor excessivo, perigo manifesto, não cumprir o contrato, ofensas.', 'Atrasos de salário repetidos estão entre os casos mais comuns.', 'O empregado recebe as verbas de uma dispensa sem justa causa.'],
  [('O que diz a lei', ['O art. 483 permite ao empregado considerar rescindido o contrato quando forem exigidos serviços superiores às suas forças ou contrários à lei; for tratado com rigor excessivo; correr perigo manifesto de mal considerável; o empregador não cumprir as obrigações do contrato; houver ato lesivo da honra; houver ofensa física; ou o empregador reduzir o trabalho por peça ou tarefa afetando o salário.']),
   ('Como evitar', ['- Pague o salário até o [[pagamento-do-salario|5º dia útil]] e deposite o [[fgts-deposito-e-multa-de-40|FGTS]] em dia.', '- Trate a equipe com respeito e combata o assédio.', '- Cumpra o que está no contrato e na convenção.'])],
  fontes=[('CLT, art. 483', clt('483'))], tags='rescisao indireta justa causa do empregador atraso salario fgts nao depositado', cta='rescisao')

A('demissao-por-acordo', 'Demissão por acordo: metade do aviso e multa de 20%', 'Desligamento',
  'CLT, art. 484-A', 'No acordo, o aviso indenizado e a multa do FGTS são pagos pela metade. O empregado saca até 80% do FGTS e não recebe seguro-desemprego.',
  'A demissão por acordo, criada pela Reforma Trabalhista, permite encerrar o contrato quando empresa e empregado querem. Algumas verbas são pagas pela metade.',
  ['Aviso prévio indenizado pela metade.', 'Multa do FGTS de 20% (metade de 40%).', 'Demais verbas integrais: saldo, 13º, férias com um terço.', 'Saque de até 80% do FGTS e sem seguro-desemprego.'],
  [('O que diz a lei', ['O art. 484-A permite a extinção do contrato por acordo entre empregado e empregador. São devidas por metade o aviso prévio, se indenizado, e a indenização sobre o saldo do FGTS; as demais verbas trabalhistas são pagas integralmente. O § 1º permite movimentar até 80% do FGTS, e o § 2º diz que o acordo não dá direito ao seguro-desemprego.']),
   ('Cuidados', ['- O acordo precisa ser de vontade real das duas partes. Pressionar o funcionário a aceitar pode levar à anulação.', '- Formalize por escrito e informe no eSocial com o motivo correto.'])],
  fontes=[('CLT, art. 484-A', clt('484a'))], tags='demissao por acordo comum acordo 484-a 20% 80% fgts', cta='rescisao')

A('fgts-deposito-e-multa-de-40', 'FGTS: depósito de 8% até o dia 20 e multa de 40%', 'Desligamento',
  'Lei 8.036/1990, arts. 15 e 18', 'Depósito de 8% da remuneração (2% para aprendiz) até o dia 20 do mês seguinte pelo FGTS Digital. Na dispensa sem justa causa, multa de 40%.',
  'A empresa deposita todo mês 8% da remuneração de cada empregado no FGTS, até o dia 20 do mês seguinte, pelo FGTS Digital. Na dispensa sem justa causa, paga multa de 40% sobre o saldo do contrato.',
  ['8% da remuneração do mês, inclusive horas extras, adicionais e 13º (art. 15).', 'Aprendiz: 2%.', 'Prazo: até o dia 20 do mês seguinte; sem dia útil bancário, antecipa.', 'Multa de 40% na dispensa sem justa causa e 20% no acordo e na culpa recíproca (art. 18).'],
  [('Depósito', ['Pelo art. 15 da Lei 8.036/1990, o empregador deposita até o dia 20 de cada mês o valor de 8% da remuneração paga ou devida no mês anterior. Desde 2024 o recolhimento é feito pelo FGTS Digital, com a guia gerada a partir dos dados do eSocial. Se o dia 20 não for dia útil bancário, o pagamento deve ser antecipado.']),
   ('Multa', ['O art. 18, § 1º, prevê a multa de 40% sobre o montante dos depósitos feitos durante o contrato, atualizados, na dispensa sem justa causa. Na culpa recíproca e na força maior, 20% (§ 2º). Na [[demissao-por-acordo|demissão por acordo]], também 20%.']),
   ('Atenção', ['- FGTS em atraso pode levar à [[rescisao-indireta|rescisão indireta]].', '- O aviso prévio indenizado também tem FGTS.'])],
  fontes=[('Lei 8.036/1990', L8036), ('gov.br: FGTS Digital', FGTS_DIGITAL)], tags='fgts 8% dia 20 fgts digital multa 40% deposito guia aprendiz 2%', cta='rescisao')

A('seguro-desemprego', 'Seguro-desemprego: quem tem direito', 'Desligamento',
  'Lei 7.998/1990, art. 3º', 'Tem direito quem foi dispensado sem justa causa e trabalhou 12 meses nos últimos 18 (1º pedido), 9 nos últimos 12 (2º) ou 6 meses (demais).',
  'O seguro-desemprego é pago pelo governo a quem foi dispensado sem justa causa e cumpriu o tempo mínimo de trabalho com carteira. A empresa só precisa informar a dispensa corretamente.',
  ['Só na dispensa sem justa causa ou na rescisão indireta.', '1º pedido: pelo menos 12 meses de salário nos últimos 18 meses.', '2º pedido: 9 meses nos últimos 12.', 'Pedidos seguintes: cada um dos 6 meses anteriores à dispensa.'],
  [('O que diz a lei', ['O art. 3º, I, da Lei 7.998/1990 exige ter recebido salários de pessoa jurídica ou física equiparada relativos a pelo menos 12 meses nos últimos 18 meses, na primeira solicitação; 9 meses nos últimos 12, na segunda; e cada um dos 6 meses imediatamente anteriores, nas demais.']),
   ('O papel da empresa', ['A empresa informa o desligamento no eSocial com o motivo correto. Com isso, o empregado pede o benefício pelos canais do governo. Pedido de demissão, [[demissao-por-acordo|acordo]] e [[justa-causa|justa causa]] não dão direito.'])],
  fontes=[('Lei 7.998/1990, art. 3º', L7998)], tags='seguro desemprego direito 12 meses 18 meses parcelas', cta='rescisao')

# ======================================================================
# LICENÇAS E ESTABILIDADE
# ======================================================================
A('licenca-paternidade', 'Licença-paternidade: 10 dias em 2027, 15 em 2028 e 20 em 2029', 'Licenças e estabilidade',
  'Lei 15.371/2026; ADCT, art. 10, § 1º; Lei 11.770/2008', 'A Lei 15.371/2026 amplia a licença-paternidade para 10 dias a partir de 1º/01/2027, cria o salário-paternidade e garante emprego ao pai. Veja o calendário.',
  'A Lei 15.371/2026 ampliou a licença-paternidade e criou o salário-paternidade. Até 31 de dezembro de 2026 continuam valendo os 5 dias; a partir de 1º de janeiro de 2027, a licença passa a 10 dias, e depois sobe em etapas.',
  ['Até 31/12/2026: 5 dias (ADCT, art. 10, § 1º), ou 20 dias na Empresa Cidadã.', 'A partir de 01/01/2027: 10 dias.', 'A partir de 01/01/2028: 15 dias. A partir de 01/01/2029: 20 dias, se cumprida a meta fiscal prevista na lei.',
   'Garantia de emprego desde o início da licença até 1 mês depois do fim.', 'Empresa Cidadã: mais 15 dias.'],
  [('O calendário', ['A Lei 15.371/2026, publicada no Diário Oficial em 1º de abril de 2026, entra em vigor em 1º de janeiro de 2027. A licença passa a ser de 10 dias em 2027, 15 dias em 2028 e 20 dias a partir de 2029; a etapa de 20 dias depende do cumprimento da meta fiscal prevista na própria lei.',
      'Até lá vale a regra antiga: 5 dias (ADCT, art. 10, § 1º) e mais 15 dias na empresa que aderiu ao Programa Empresa Cidadã (Lei 11.770/2008, art. 1º, II).']),
   ('Salário-paternidade', ['A lei criou o salário-paternidade, um benefício da Previdência. Para o empregado com carteira, a empresa paga a remuneração integral durante a licença e é reembolsada pela Previdência, como já acontece com o [[licenca-maternidade|salário-maternidade]].']),
   ('Estabilidade do pai', ['A lei garante o emprego do pai desde o início da licença até 1 mês depois do seu fim. Se a dispensa vier depois de o empregado avisar sobre a licença, com o objetivo de impedir o direito, a indenização é paga em dobro.']),
   ('Outros pontos da lei', ['- Prorrogação da licença em caso de internação da mãe ou do bebê.', '- Pai que fica sozinho com o bebê, por falecimento ou ausência da mãe, tem licença equivalente à maternidade.', '- Vale também para adoção e guarda judicial para fins de adoção.', '- O empregado pode emendar as [[ferias-quando-conceder-e-fracionar|férias]] logo depois da licença, avisando com 30 dias de antecedência.', '- A licença não conta como falta para as férias.'])],
  faq=[('O filho nasceu em dezembro de 2026. São 5 ou 10 dias?', 'A lei entra em vigor em 1º de janeiro de 2027. Para nascimentos até 31/12/2026, vale a regra de 5 dias (ou 20 na Empresa Cidadã). Em caso de dúvida sobre licenças que começam num ano e terminam no outro, confirme com o contador.'),
       ('A empresa precisa aderir a algum programa?', 'Não para os novos prazos da Lei 15.371/2026, que valem para todos. A adesão ao Programa Empresa Cidadã continua dando 15 dias a mais.')],
  fontes=[('Lei 15.371/2026', L15371), ('Lei 11.770/2008 (Empresa Cidadã)', L11770), ('Previdência: lei amplia a licença-paternidade', PATERNIDADE_GOV)],
  tags='licenca paternidade pai 5 dias 10 dias 15 dias 20 dias salario paternidade 15371 2027 estabilidade pai', novo=True, pub='2026-10-11', cta='licencas')

A('licenca-maternidade', 'Licença-maternidade: 120 dias, ou 180 na Empresa Cidadã', 'Licenças e estabilidade',
  'CF, art. 7º, XVIII; CLT, arts. 392 e 396; Lei 11.770/2008', 'Licença de 120 dias, que chega a 180 na Empresa Cidadã. Gestante pode faltar para 6 consultas, e a mãe tem dois intervalos de meia hora para amamentar.',
  'A empregada tem direito a 120 dias de licença-maternidade, sem prejuízo do emprego e do salário. Na empresa que aderiu ao Programa Empresa Cidadã, a licença pode chegar a 180 dias.',
  ['120 dias de licença (CF, art. 7º, XVIII; CLT, art. 392).', 'Mais 60 dias na Empresa Cidadã (Lei 11.770/2008, art. 1º, I).', 'Dispensa do trabalho para pelo menos 6 consultas e exames (art. 392, § 4º, II).', 'Dois descansos de meia hora por dia para amamentar até o bebê fazer 6 meses (art. 396).'],
  [('O pagamento', ['O salário-maternidade da empregada é pago pela empresa, que compensa o valor nas contribuições ao INSS. Para a mãe adotante a licença também é de 120 dias (art. 392-A).']),
   ('Internação', ['O STF decidiu (ADI 6327) que, em caso de internação da mãe ou do bebê por mais de duas semanas após o parto, a licença e o salário-maternidade começam a contar da alta hospitalar.']),
   ('Estabilidade', ['A gestante tem garantia de emprego da confirmação da gravidez até 5 meses após o parto. Veja [[estabilidade-da-gestante|estabilidade da gestante]].'])],
  fontes=[('CLT, art. 392', clt('392')), ('CLT, art. 396', clt('396')), ('Lei 11.770/2008', L11770), ('Constituição Federal, art. 7º, XVIII', CF)],
  tags='licenca maternidade 120 dias 180 dias empresa cidada amamentacao gestante consultas salario maternidade', cta='licencas')

A('estabilidade-da-gestante', 'Estabilidade da gestante: da confirmação até 5 meses após o parto', 'Licenças e estabilidade',
  'ADCT, art. 10, II, "b"; CLT, art. 391-A', 'A gestante não pode ser dispensada sem justa causa da confirmação da gravidez até 5 meses após o parto, mesmo se a gravidez for descoberta no aviso prévio.',
  'A empregada gestante tem garantia de emprego desde a confirmação da gravidez até 5 meses depois do parto. A regra vale mesmo que a empresa não saiba da gravidez e mesmo durante o aviso prévio.',
  ['Garantia da confirmação da gravidez até 5 meses após o parto (ADCT, art. 10, II, b).', 'Vale também se a gravidez for confirmada durante o aviso prévio (CLT, art. 391-A).', 'Vale para quem obtém guarda para adoção (art. 391-A, parágrafo único).', 'Desconhecimento da empresa não afasta o direito.'],
  [('O que diz a lei', ['O ADCT, art. 10, II, b, veda a dispensa arbitrária ou sem justa causa da empregada gestante, desde a confirmação da gravidez até cinco meses após o parto. O art. 391-A da CLT garante a estabilidade mesmo quando a confirmação ocorre no curso do aviso prévio trabalhado ou indenizado.']),
   ('Contrato de experiência', ['A jurisprudência do TST (Súmula 244, III) reconhece a estabilidade também no [[contrato-de-experiencia|contrato de experiência]].']),
   ('Se a dispensa já aconteceu', ['Se a empresa dispensar e depois souber da gravidez, o melhor caminho costuma ser a reintegração. Se o período de estabilidade já passou, o valor é pago como indenização.'])],
  fontes=[('Constituição Federal, ADCT, art. 10', CF), ('CLT, art. 391-A', clt('391a'))], tags='estabilidade gestante gravida demissao 5 meses parto aviso previo', cta='licencas')

A('estabilidade-por-acidente-de-trabalho', 'Estabilidade por acidente de trabalho: 12 meses', 'Licenças e estabilidade',
  'Lei 8.213/1991, art. 118', 'Quem sofreu acidente de trabalho e recebeu auxílio acidentário tem garantia de emprego por 12 meses depois de voltar.',
  'O empregado que sofreu acidente de trabalho tem garantia de emprego por 12 meses depois do fim do benefício por incapacidade acidentário, independentemente de receber auxílio-acidente.',
  ['Garantia de 12 meses após a alta do benefício acidentário (art. 118).', 'Exige afastamento de mais de 15 dias com benefício do INSS, salvo doença ocupacional descoberta depois.', 'Doença ocupacional é equiparada a acidente de trabalho.', 'O afastamento acidentário tem depósito de FGTS.'],
  [('O que diz a lei', ['O art. 118 da Lei 8.213/1991 garante ao segurado que sofreu acidente do trabalho a manutenção do contrato pelo prazo mínimo de 12 meses após a cessação do auxílio acidentário. O antigo auxílio-doença hoje se chama benefício por incapacidade temporária.']),
   ('Requisitos', ['A Súmula 378 do TST exige afastamento superior a 15 dias e recebimento do benefício acidentário, salvo se a doença profissional com relação com o trabalho for constatada depois da dispensa.']),
   ('O que fazer', ['- Emita a CAT (comunicação de acidente de trabalho) e envie pelo eSocial.', '- Pague os 15 primeiros dias e encaminhe ao INSS. Veja [[afastamento-por-doenca-15-primeiros-dias|afastamento]].', '- Faça o exame de retorno antes de o funcionário voltar.'])],
  fontes=[('Lei 8.213/1991, art. 118', L8213)], tags='estabilidade acidente de trabalho 12 meses cat doenca ocupacional auxilio acidentario', cta='licencas')

A('afastamento-por-doenca-15-primeiros-dias', 'Afastamento por doença: a empresa paga os 15 primeiros dias', 'Licenças e estabilidade',
  'Lei 8.213/1991, art. 60, § 3º', 'Nos 15 primeiros dias de afastamento por doença, a empresa paga o salário. A partir do 16º dia, o empregado é encaminhado ao INSS.',
  'Quando o funcionário fica doente, a empresa paga o salário dos primeiros 15 dias de afastamento. A partir do 16º dia, ele é encaminhado ao INSS para o benefício por incapacidade temporária.',
  ['Primeiros 15 dias: salário pago pela empresa (art. 60, § 3º).', 'A partir do 16º dia: INSS.', 'Afastamentos pela mesma doença próximos uns dos outros podem ser somados.', 'Na volta de afastamento de 30 dias ou mais, exame de retorno antes de trabalhar.'],
  [('O que diz a lei', ['O § 3º do art. 60 da Lei 8.213/1991 diz que, durante os primeiros 15 dias consecutivos de afastamento por motivo de doença, cabe à empresa pagar ao segurado empregado o seu salário integral.']),
   ('Atestados', ['Os atestados dos 15 primeiros dias justificam as faltas. Veja a [[atestado-medico|ordem dos atestados da Lei 605]].']),
   ('Na volta', ['Pela NR-7, o exame de retorno ao trabalho é feito antes da volta de quem ficou afastado 30 dias ou mais por doença ou acidente. Veja [[exames-ocupacionais-aso|exames ocupacionais]].'])],
  fontes=[('Lei 8.213/1991, art. 60', L8213)], tags='afastamento doenca 15 dias inss auxilio doenca beneficio incapacidade', cta='licencas')

A('atestado-medico', 'Atestado médico: quando abona a falta e a ordem da lei', 'Licenças e estabilidade',
  'Lei 605/1949, art. 6º, § 2º; Lei 8.213/1991, art. 60, § 3º', 'A doença comprovada por atestado justifica a falta e não tira o DSR. A Lei 605 traz a ordem dos médicos que podem atestar.',
  'A falta por doença comprovada por atestado médico é justificada: não pode ser descontada e não tira o descanso semanal remunerado. A Lei 605/1949 diz quais atestados valem e em que ordem.',
  ['Doença comprovada justifica a falta (Lei 605/1949, art. 6º).', 'Ordem dos atestados: médico do INSS; do SESC ou SESI; da empresa ou convênio; do serviço público de saúde; e médico escolhido pelo empregado.', 'Até 15 dias de afastamento, a empresa paga o salário.', 'Atestado falso pode levar à [[justa-causa|justa causa]].'],
  [('O que diz a lei', ['O § 2º do art. 6º da Lei 605/1949 diz que a doença será comprovada mediante atestado de médico da instituição da previdência social a que estiver filiado o empregado e, na falta deste e sucessivamente, de médico do SESC ou SESI; de médico da empresa ou por ela designado; de médico a serviço de repartição federal, estadual ou municipal incumbida de assuntos de higiene ou saúde pública; ou, não existindo estes, de médico de sua escolha.',
      'Na prática, a maioria das empresas aceita o atestado do médico que atendeu o funcionário. Se a empresa tem médico próprio ou convênio, pode prever no regulamento interno que o atestado passe por ele.']),
   ('Declaração de comparecimento', ['A declaração de comparecimento a consulta cobre só o período em que o funcionário esteve no atendimento. As [[faltas-justificadas-por-lei|faltas previstas no art. 473 da CLT]], como os exames preventivos, têm regras próprias.']),
   ('Boas práticas', ['- Defina por escrito o prazo para entregar o atestado.', '- Guarde os atestados com acesso restrito: são dados de saúde protegidos pela [[lgpd-dados-dos-funcionarios|LGPD]].', '- Atestados que somam mais de 15 dias pela mesma doença levam ao INSS.'])],
  fontes=[('Lei 605/1949, art. 6º', L605), ('Lei 8.213/1991, art. 60', L8213)], tags='atestado medico falta abonada cid ordem atestados declaracao de comparecimento', novo=True, pub=HOJE, cta='licencas')

A('cipa-estabilidade', 'CIPA: estabilidade do cipeiro e prevenção do assédio', 'Licenças e estabilidade',
  'ADCT, art. 10, II, "a"; CLT, art. 165; NR-5', 'O empregado eleito para a CIPA tem garantia de emprego desde a candidatura até 1 ano após o fim do mandato.',
  'O empregado eleito para a CIPA, a comissão interna de prevenção de acidentes e de assédio, não pode ser dispensado sem justa causa desde o registro da candidatura até 1 ano depois do fim do mandato.',
  ['Garantia do registro da candidatura até 1 ano após o mandato (ADCT, art. 10, II, a).', 'Vale para o titular e o suplente eleitos pelos empregados.', 'Não vale para os indicados pela empresa.', 'Empresas que não precisam de CIPA completa nomeiam um representante, conforme a NR-5.'],
  [('O que diz a lei', ['O ADCT, art. 10, II, a, veda a dispensa arbitrária ou sem justa causa do empregado eleito para cargo de direção de comissões internas de prevenção de acidentes, desde o registro de sua candidatura até um ano após o final de seu mandato. O art. 165 da CLT trata do mesmo direito.']),
   ('Assédio', ['A Lei 14.457/2022 incluiu a prevenção e o combate ao assédio sexual e a outras formas de violência no trabalho entre as atribuições da CIPA. Veja também [[riscos-psicossociais-nr-1|riscos psicossociais na NR-1]].']),
   ('Quem precisa de CIPA', ['A NR-5 define o tamanho da comissão conforme o número de empregados e o grau de risco da atividade. Estabelecimentos abaixo do mínimo nomeiam um representante da organização para cumprir os objetivos da norma.'])],
  fontes=[('CLT, art. 165', clt('165')), ('Constituição Federal, ADCT, art. 10', CF), ('Normas Regulamentadoras vigentes (NR-5)', NRS)],
  tags='cipa cipeiro estabilidade nr-5 assedio comissao', cta='licencas')

A('faltas-justificadas-por-lei', 'Faltas justificadas por lei (art. 473 da CLT)', 'Licenças e estabilidade',
  'CLT, art. 473; Lei 15.377/2026', 'Casamento, falecimento, doação de sangue, exames preventivos e outras faltas que não podem ser descontadas. Desde 2026 a empresa deve informar o direito aos exames.',
  'O art. 473 da CLT lista as faltas que o empregado pode ter sem desconto no salário. A Lei 15.377/2026 obrigou a empresa a informar os empregados sobre o direito de faltar para exames preventivos.',
  ['Até 2 dias seguidos por falecimento de cônjuge, pais, filhos, irmãos ou dependente.', 'Até 3 dias seguidos por casamento.', '1 dia a cada 12 meses para doar sangue.', 'Até 3 dias a cada 12 meses para exames preventivos de câncer, e a empresa deve avisar desse direito.'],
  [('A lista do art. 473', ['- Até 2 dias consecutivos por falecimento do cônjuge, ascendente, descendente, irmão ou dependente declarado na carteira.',
      '- Até 3 dias consecutivos por casamento.', '- [[licenca-paternidade|Licença-paternidade]], com os novos prazos da Lei 15.371/2026.', '- 1 dia a cada 12 meses para doação voluntária de sangue.', '- Até 2 dias para alistamento eleitoral.', '- Exigências do serviço militar.', '- Dias de prova de vestibular.', '- Tempo necessário para comparecer em juízo.',
      '- Até 2 dias para acompanhar consultas e exames da esposa ou companheira grávida.', '- 1 dia por ano para acompanhar filho de até 6 anos em consulta médica.', '- Até 3 dias a cada 12 meses para exames preventivos de câncer, comprovados.']),
   ('Novidade de 2026', ['A Lei 15.377/2026, em vigor desde abril de 2026, incluiu o § 3º no art. 473: a empresa deve informar os empregados sobre o direito de faltar para os exames preventivos. A mesma lei criou o art. 169-A, que obriga a informar sobre campanhas de vacinação e de prevenção dos cânceres de mama, colo do útero e próstata e sobre o HPV.']),
   ('Atenção', ['A convenção coletiva pode ampliar esses prazos. Faltas por doença seguem o [[atestado-medico|atestado médico]].'])],
  fontes=[('CLT, art. 473', clt('473')), ('Lei 15.377/2026', L15377)], tags='faltas justificadas abonadas casamento falecimento nojo doacao de sangue exames preventivos 473', cta='licencas')

# ======================================================================
# CONTRATAÇÃO
# ======================================================================
A('contrato-de-experiencia', 'Contrato de experiência: até 90 dias e uma prorrogação', 'Contratação',
  'CLT, arts. 443, 445, 451, 479 e 480', 'O contrato de experiência dura no máximo 90 dias e pode ser prorrogado uma vez. Veja o que acontece se passar do prazo ou terminar antes.',
  'O contrato de experiência serve para empresa e funcionário se conhecerem. Dura no máximo 90 dias e pode ser prorrogado uma única vez dentro desse limite.',
  ['Prazo máximo de 90 dias (art. 445, parágrafo único).', 'Uma prorrogação só, dentro dos 90 dias, por exemplo 45 + 45 (art. 451).', 'Passou do prazo ou prorrogou duas vezes: vira contrato por prazo indeterminado.', 'Rompimento antes do fim pela empresa: indenização de metade dos dias que faltavam (art. 479).'],
  [('O que diz a lei', ['O art. 443 permite contratos por prazo determinado, entre eles o de experiência. O art. 445, parágrafo único, limita a 90 dias. O art. 451 diz que o contrato prorrogado mais de uma vez passa a vigorar sem prazo.']),
   ('Fim antes do prazo', ['- **Pela empresa, sem justa causa:** paga metade da remuneração dos dias que faltavam (art. 479).', '- **Pelo empregado:** indeniza a empresa pelos prejuízos, até o limite que a empresa pagaria (art. 480).', '- Se o contrato tiver cláusula de rescisão antecipada, valem as regras do [[aviso-previo|aviso prévio]] (art. 481).']),
   ('No fim do prazo', ['Terminando no dia combinado, o empregado recebe saldo de salário, 13º e férias proporcionais com um terço e saca o FGTS, sem multa de 40% nem aviso.']),
   ('Atenção', ['A [[estabilidade-da-gestante|estabilidade da gestante]] e a de [[estabilidade-por-acidente-de-trabalho|acidente de trabalho]] também são reconhecidas pela Justiça no contrato de experiência.'])],
  fontes=[('CLT, art. 445', clt('445')), ('CLT, art. 451', clt('451')), ('CLT, art. 479', clt('479'))], tags='contrato de experiencia 90 dias 45 dias prorrogacao periodo de experiencia', cta='contrato')

A('trabalho-intermitente', 'Trabalho intermitente: convocação e pagamento', 'Contratação',
  'CLT, art. 452-A', 'No intermitente, o empregado é chamado quando há serviço, com 3 dias de antecedência, e recebe por hora, nunca menos que o valor-hora do mínimo.',
  'No contrato intermitente, o funcionário trabalha quando é chamado e recebe pelas horas trabalhadas. É útil para picos de movimento, mas exige contrato escrito e regras de convocação.',
  ['Contrato escrito com o valor da hora (art. 452-A).', 'Hora nunca abaixo do valor-hora do salário mínimo ou do que recebem os colegas da mesma função.', 'Convocação com pelo menos 3 dias corridos de antecedência; resposta em 1 dia útil.', 'Ao fim de cada período: salário, férias e 13º proporcionais com um terço, DSR e adicionais.'],
  [('O que diz a lei', ['O art. 452-A exige contrato escrito com o valor da hora de trabalho. O § 1º prevê a convocação por qualquer meio eficaz com pelo menos 3 dias corridos de antecedência; pelo § 2º, o empregado tem 1 dia útil para responder e o silêncio é recusa. A recusa não é insubordinação (§ 3º).',
      'O § 6º manda pagar, ao fim de cada período de prestação de serviço, a remuneração, as férias proporcionais com um terço, o 13º proporcional, o repouso semanal remunerado e os adicionais legais. A empresa recolhe INSS e FGTS sobre esses valores.']),
   ('Valor da hora em 2027', ['Com o [[salario-minimo-2027|salário mínimo de 2027]], a hora não pode ser menor que R$ 8,30 até 15/12/2027 e R$ 8,72 a partir de 16/12/2027, nem menor que o valor pago aos empregados que fazem a mesma função. Em 2026 o mínimo por hora era de R$ 7,37.']),
   ('Férias', ['A cada 12 meses, o intermitente tem direito a usufruir 1 mês de férias, período em que não pode ser convocado pela mesma empresa (§ 9º).'])],
  fontes=[('CLT, art. 452-A', clt('452a'))], tags='intermitente contrato intermitente convocacao 3 dias hora freelancer picos', cta='contrato')

A('teletrabalho-home-office', 'Teletrabalho e home office: o que precisa estar no contrato', 'Contratação',
  'CLT, arts. 75-A a 75-F', 'O teletrabalho deve constar no contrato. Equipamentos e despesas são definidos por escrito. A volta ao presencial exige 15 dias de transição.',
  'O teletrabalho, ou home office, precisa estar previsto no contrato. Quem paga equipamentos e despesas é combinado por escrito, e a mudança de regime tem regras próprias.',
  ['Deve constar expressamente no contrato (art. 75-C).', 'Presencial para teletrabalho: por acordo entre as partes.', 'Teletrabalho para presencial: decisão da empresa, com 15 dias de transição (art. 75-C, § 2º).', 'Equipamentos e despesas definidos em contrato escrito e não são salário (art. 75-D).'],
  [('O que diz a lei', ['Os arts. 75-A a 75-F tratam do teletrabalho. A Lei 14.442/2022 permitiu o teletrabalho por jornada ou por produção ou tarefa. Quem trabalha por produção fica fora do controle de jornada (art. 62, III); quem trabalha por jornada tem as horas controladas normalmente.']),
   ('Regime híbrido', ['O comparecimento à empresa, ainda que habitual, para atividades específicas não descaracteriza o teletrabalho (art. 75-B, § 1º).']),
   ('Cuidados', ['- Instrua por escrito sobre ergonomia e prevenção de doenças (art. 75-E).', '- Defina horários de contato para não invadir o descanso.'])],
  fontes=[('CLT, arts. 75-A a 75-F', clt('75a'))], tags='teletrabalho home office remoto hibrido equipamentos despesas', cta='contrato')

A('jovem-aprendiz', 'Jovem aprendiz: cota, jornada e contrato', 'Contratação',
  'CLT, arts. 428 a 433; Lei 8.036/1990, art. 15, § 7º', 'Estabelecimentos com funções que exigem formação devem ter de 5% a 15% de aprendizes; micro e pequenas empresas estão dispensadas. Jornada de até 6 horas.',
  'O aprendiz tem de 14 a 24 anos, sem limite de idade para pessoa com deficiência, e combina trabalho com curso de formação. Estabelecimentos de qualquer porte, exceto micro e pequenas empresas, precisam cumprir uma cota.',
  ['Idade de 14 a 24 anos; sem limite para pessoa com deficiência (art. 428).', 'Contrato escrito de até 2 anos, com curso de aprendizagem.', 'Cota de 5% a 15% dos empregados em funções que exigem formação profissional (art. 429).', 'ME e EPP não são obrigadas (LC 123/2006, art. 51, III). FGTS de 2%.'],
  [('A cota', ['O art. 429 obriga os estabelecimentos de qualquer natureza a empregar e matricular em cursos de aprendizagem de 5% a 15% dos trabalhadores cujas funções demandem formação profissional. Microempresas e empresas de pequeno porte são dispensadas pelo Estatuto da Micro e Pequena Empresa, mas podem contratar aprendizes se quiserem.']),
   ('Jornada e salário', ['A jornada é de até 6 horas por dia, proibidas a prorrogação e a compensação. Pode ser de até 8 horas para quem já concluiu o ensino fundamental, se nelas forem computadas as horas de aprendizagem teórica (art. 432). O salário é, no mínimo, o salário mínimo por hora, salvo condição mais favorável. O FGTS é de 2% (Lei 8.036/1990, art. 15, § 7º).']),
   ('Estatuto do Aprendiz', ['O projeto do Estatuto do Aprendiz (PL 6.461/2019) foi aprovado com mudanças pelo Senado em 02/12/2026 e voltou para a Câmara. Ainda não é lei: até ser aprovado e sancionado, valem as regras atuais da CLT.'])],
  fontes=[('CLT, art. 428', clt('428')), ('CLT, art. 429', clt('429')), ('Agência Senado: Estatuto do Aprendiz volta para a Câmara', APRENDIZ_SENADO)],
  tags='jovem aprendiz aprendizagem cota 5% 15% menor aprendiz 14 a 24 anos estatuto do aprendiz', cta='contrato')

A('estagio', 'Estágio: jornada, bolsa e duração', 'Contratação',
  'Lei 11.788/2008', 'Estágio exige termo de compromisso com a escola, jornada de até 6 horas, no máximo 2 anos e recesso de 30 dias por ano. Bolsa é obrigatória no não obrigatório.',
  'Estágio não é emprego, mas tem regras rígidas. Sem termo de compromisso com a escola ou com desvio de função, o estágio pode virar vínculo de emprego.',
  ['Termo de compromisso entre estudante, empresa e escola.', 'Até 6 horas por dia e 30 por semana (ensino superior, profissional e médio regular); 4 e 20 em outros casos.', 'Máximo de 2 anos na mesma empresa, salvo pessoa com deficiência.', 'Estágio não obrigatório: bolsa e auxílio-transporte obrigatórios.'],
  [('Regras principais', ['- Jornada: até 4 horas diárias e 20 semanais para educação especial e anos finais do fundamental; até 6 e 30 para ensino superior, educação profissional e ensino médio regular (art. 10).', '- Duração: até 2 anos na mesma parte concedente, exceto estagiário com deficiência (art. 11).', '- Bolsa e auxílio-transporte: compulsórios no estágio não obrigatório (art. 12).', '- Recesso de 30 dias quando o estágio durar 1 ano ou mais, proporcional se menor, remunerado quando houver bolsa (art. 13).', '- Seguro contra acidentes pessoais (art. 9º, IV).', '- Cada supervisor acompanha até 10 estagiários (art. 9º, III).']),
   ('Limite de estagiários', ['O art. 17 limita o número de estagiários conforme o quadro de pessoal: 1 estagiário para até 5 empregados; até 2 para 6 a 10; até 5 para 11 a 25; e até 20% acima de 25 empregados. Esse limite não se aplica aos estagiários de nível superior e de nível médio profissional (art. 17, § 4º).'])],
  fontes=[('Lei 11.788/2008', L11788)], tags='estagio estagiario bolsa termo de compromisso 6 horas 30 horas recesso', cta='contrato')

A('cota-de-pcd', 'Cota de pessoas com deficiência (PcD): de 2% a 5%', 'Contratação',
  'Lei 8.213/1991, art. 93', 'Empresas com 100 ou mais empregados devem preencher de 2% a 5% das vagas com pessoas com deficiência ou reabilitadas.',
  'A empresa com 100 ou mais empregados precisa preencher parte das vagas com pessoas com deficiência ou reabilitadas pela Previdência. O percentual vai de 2% a 5%, conforme o tamanho.',
  ['De 100 a 200 empregados: 2%.', 'De 201 a 500: 3%.', 'De 501 a 1.000: 4%.', 'Acima de 1.000: 5%.'],
  [('O que diz a lei', ['O art. 93 da Lei 8.213/1991 obriga a empresa com 100 ou mais empregados a preencher de 2% a 5% dos seus cargos com beneficiários reabilitados ou pessoas com deficiência habilitadas. A conta considera o total de empregados da empresa, somando todos os estabelecimentos.',
      'A dispensa de pessoa com deficiência ou reabilitada, quando a empresa está abaixo da cota, só pode ocorrer depois da contratação de outra pessoa em condição semelhante (art. 93, § 1º).']),
   ('Fiscalização', ['A Inspeção do Trabalho fiscaliza a cota com os dados do eSocial. O Ministério do Trabalho mantém página sobre a inclusão da pessoa com deficiência com orientações aos empregadores.']),
   ('Aprendiz com deficiência', ['O [[jovem-aprendiz|aprendiz]] com deficiência não tem limite de idade nem de duração do contrato.'])],
  fontes=[('Lei 8.213/1991, art. 93', L8213), ('MTE: inclusão da pessoa com deficiência', PCD_MTE)], tags='pcd pessoa com deficiencia cota 2% 5% 100 empregados reabilitado lei de cotas', novo=True, pub=HOJE, cta='contrato')

A('esocial-na-admissao', 'eSocial na admissão e no dia a dia do RH', 'Contratação',
  'Leiautes e Manual de Orientação do eSocial', 'A admissão precisa chegar ao eSocial antes do início do trabalho. Veja os principais eventos do RH, incluindo o S-2206 da nova jornada.',
  'O eSocial é o sistema do governo que recebe as informações trabalhistas, previdenciárias e de FGTS. A admissão precisa ser informada antes de o funcionário começar a trabalhar.',
  ['Admissão: o registro precisa chegar ao eSocial antes do início das atividades.', 'Alterações de contrato, como a nova jornada da EC 141/2026, vão pelo evento S-2206.', 'A folha mensal alimenta o INSS, o imposto de renda e o FGTS Digital.', 'Desligamento, afastamentos e exames também têm eventos próprios.'],
  [('Admissão', ['A admissão é informada pelo evento S-2200 antes de o empregado começar. O eSocial também prevê um evento simplificado de admissão preliminar (S-2190), que depois é completado pelo S-2200 no prazo do Manual de Orientação. Confira os prazos atualizados no portal do eSocial.']),
   ('Eventos que o RH mais usa', ['- **S-2200:** cadastro do empregado e do contrato.', '- **S-2206:** alteração de contrato (salário, função, jornada).', '- **S-2230:** afastamentos.', '- **S-2210, S-2220 e S-2240:** acidente de trabalho (CAT), exames ocupacionais e condições do ambiente.', '- **S-2299:** desligamento.', '- **S-1200 e S-1210:** remuneração e pagamentos da folha.']),
   ('Nova jornada de 2026', ['O eSocial informou, em notícia de 27/11/2026, que todos os vínculos ativos devem ter a nova jornada enviada pelo S-2206 até 15/01/2027, mesmo os que já estavam dentro do novo limite. Admissões a partir de 16/12/2026 já usam os novos campos no S-2200. Veja [[escala-5x2-jornada-42-horas|escala 5x2]].'])],
  fontes=[('Portal do eSocial', ESOCIAL), ('eSocial: prazo para informar as novas jornadas', ESOCIAL_5X2)], tags='esocial admissao s-2200 s-2206 s-2299 eventos prazo registro empregado', cta='contrato')

# ======================================================================
# SAÚDE E SEGURANÇA
# ======================================================================
A('riscos-psicossociais-nr-1', 'Riscos psicossociais na NR-1: obrigatório desde 26/05/2026', 'Saúde e segurança',
  'NR-1, capítulo 1.5 (Portaria MTE 1.419/2024)', 'Desde 26/05/2026 o gerenciamento de riscos da NR-1 inclui fatores psicossociais, como sobrecarga, metas abusivas e assédio. Veja o que a loja precisa fazer.',
  'A NR-1 obriga toda empresa com empregados a gerenciar os riscos ocupacionais. Desde 26 de maio de 2026, esse gerenciamento inclui os fatores de risco psicossociais, como sobrecarga, pressão por metas, jornadas excessivas e assédio.',
  ['Exigência em vigor desde 26/05/2026, data mantida pela comissão tripartite (CTPP).', 'Os riscos psicossociais entram no inventário de riscos e no plano de ação do PGR.', 'Exemplos: metas abusivas, sobrecarga, falta de pausas, conflitos, assédio moral e sexual.', 'O Ministério do Trabalho publicou guia sobre fatores de risco psicossociais e manual do capítulo 1.5.'],
  [('O que mudou', ['A NR-1 trata do Gerenciamento de Riscos Ocupacionais (GRO) e do Programa de Gerenciamento de Riscos (PGR). A Portaria MTE 1.419/2024 deu nova redação ao capítulo 1.5 da NR-1, com vigência a partir de 26 de maio de 2026, e incluiu expressamente os fatores de risco psicossociais relacionados ao trabalho no gerenciamento de riscos. Segundo a Fundacentro, a CTPP manteve a exigência a partir de 26 de maio de 2026.']),
   ('O que a loja precisa fazer', ['- Identificar, no PGR, situações que causam estresse e adoecimento: metas inalcançáveis, escalas apertadas, falta de intervalo, conflitos com clientes, assédio.', '- Ouvir os funcionários, por conversa ou questionário.', '- Definir ações: redistribuir tarefas, rever metas e escalas, criar canal de denúncia, treinar gestores.', '- Registrar e acompanhar os resultados.']),
   ('Ligação com outras regras', ['- A [[cipa-estabilidade|CIPA]] também atua na prevenção do assédio (Lei 14.457/2022).', '- Respeitar [[intervalo-para-almoco-intrajornada|intervalos]], [[intervalo-entre-jornadas-interjornada|descanso entre jornadas]] e a [[escala-5x2-jornada-42-horas|nova jornada]] ajuda a reduzir os riscos.'])],
  fontes=[('NR-1 (página oficial)', NR1), ('Fundacentro: CTPP mantém exigência a partir de maio', NR1_PSICO)],
  tags='nr-1 nr1 riscos psicossociais saude mental pgr gro assedio burnout estresse 26 de maio', novo=True, pub=HOJE, cta='saude')

A('insalubridade', 'Insalubridade: 10%, 20% ou 40% do salário mínimo', 'Saúde e segurança',
  'CLT, arts. 189 a 192; NR-15', 'O adicional de insalubridade é de 40%, 20% ou 10% do salário mínimo, conforme o grau apontado em laudo técnico. Em 2027: R$ 697,20, R$ 348,60 ou R$ 174,30.',
  'Quem trabalha exposto a agentes nocivos à saúde acima dos limites da NR-15 tem direito ao adicional de insalubridade, calculado sobre o salário mínimo conforme o grau definido em laudo.',
  ['Grau máximo: 40%. Médio: 20%. Mínimo: 10% (art. 192).', 'Base: salário mínimo. Em 2027: R$ 697,20, R$ 348,60 ou R$ 174,30 (em 2026: R$ 648,40, R$ 324,20 ou R$ 162,10).', 'Depende de laudo técnico de médico ou engenheiro do trabalho.', 'Não se acumula com a periculosidade: o empregado escolhe um.'],
  [('O que diz a lei', ['O art. 189 define como insalubres as atividades que expõem o empregado a agentes nocivos à saúde acima dos limites de tolerância. O art. 192 fixa o adicional de 40%, 20% ou 10% do salário mínimo. A NR-15 lista os agentes e os limites.', 'Com o [[salario-minimo-2027|salário mínimo de 2027]], de R$ 1.743,00, o adicional de janeiro de 2027 em diante é de R$ 697,20 no grau máximo, R$ 348,60 no médio e R$ 174,30 no mínimo.']),
   ('Como eliminar', ['O fornecimento e o uso correto de EPI que neutralize o agente podem eliminar o adicional, desde que comprovado em laudo (art. 191). Entregue o EPI com registro e treine o uso.']),
   ('No comércio', ['É mais comum em limpeza com produtos químicos, câmaras frias e açougues, entre outros, sempre conforme o laudo.'])],
  fontes=[('CLT, art. 192', clt('192')), ('NR-15 (texto atualizado, PDF)', NR15)], tags='insalubridade adicional 10% 20% 40% grau laudo nr-15 epi', cta='saude')

A('periculosidade', 'Periculosidade: 30% e o novo anexo de motocicleta', 'Saúde e segurança',
  'CLT, art. 193; NR-16; Portaria MTE 2.021/2025', 'O adicional de periculosidade é de 30% do salário básico. Desde abril de 2026 vale o novo Anexo V da NR-16 para quem usa motocicleta no trabalho.',
  'Quem trabalha com inflamáveis, explosivos, energia elétrica, segurança patrimonial ou motocicleta tem direito ao adicional de periculosidade de 30% sobre o salário básico.',
  ['30% sobre o salário básico, sem gratificações e prêmios (art. 193, § 1º).', 'Atividades: inflamáveis, explosivos, energia elétrica, segurança com risco de roubo ou violência e motocicleta.', 'Novo Anexo V da NR-16 para motocicleta, publicado em 03/12/2025 e em vigor 120 dias depois.', 'Não se acumula com a insalubridade (art. 193, § 2º).'],
  [('O que diz a lei', ['O art. 193 considera perigosas as atividades que impliquem risco acentuado por exposição a inflamáveis, explosivos ou energia elétrica, e a roubos ou violência física nas atividades de segurança pessoal ou patrimonial. O § 4º inclui as atividades de trabalhador em motocicleta.']),
   ('O novo anexo de motocicleta', ['A Portaria MTE 2.021/2025 publicou o novo Anexo V da NR-16, sobre atividades perigosas em motocicleta, no Diário Oficial de 03/12/2025, com vigência 120 dias depois, no início de abril de 2026. Segundo o Ministério do Trabalho, a atualização também tornou os laudos de periculosidade e insalubridade mais acessíveis aos trabalhadores.',
      'Para lojas com entregador próprio de moto, revise o laudo e a folha.']),
   ('Cálculo', ['Salário básico de R$ 2.000: adicional de R$ 600. O adicional entra em férias, 13º, FGTS e horas extras.'])],
  fontes=[('CLT, art. 193', clt('193')), ('NR-16 (página oficial)', NR16), ('MTE atualiza a NR-16 para motocicletas', MOTO_MTE)], tags='periculosidade 30% motoboy motocicleta entregador nr-16 inflamaveis eletricidade vigilante', cta='saude')

A('exames-ocupacionais-aso', 'Exames ocupacionais e ASO: admissional, periódico e demissional', 'Saúde e segurança',
  'NR-7 (PCMSO); CLT, art. 168', 'Admissional antes de começar, periódico conforme o PCMSO, de retorno, de mudança de risco e demissional em até 10 dias do fim do contrato.',
  'A NR-7 exige exames médicos ocupacionais em momentos definidos do contrato. Cada exame gera um ASO, o atestado de saúde ocupacional, que a empresa guarda e informa no eSocial.',
  ['Admissional: antes de o empregado começar a trabalhar.', 'Periódico: na frequência do PCMSO, em geral a cada 1 ou 2 anos.', 'Retorno: antes de voltar de afastamento de 30 dias ou mais por doença ou acidente.', 'Demissional: em até 10 dias do fim do contrato, dispensado se o último exame tiver menos de 135 dias (graus 1 e 2) ou 90 dias (graus 3 e 4).'],
  [('Os exames', ['- **Admissional:** antes do início das atividades.', '- **Periódico:** conforme o PCMSO e os riscos da função.', '- **Retorno ao trabalho:** antes da volta de quem ficou afastado 30 dias ou mais por doença ou acidente.', '- **Mudança de risco:** antes de mudar para função com riscos diferentes.', '- **Demissional:** em até 10 dias contados do término do contrato.']),
   ('eSocial', ['Os exames são informados pelo evento S-2220. Veja [[esocial-na-admissao|eventos do eSocial]].']),
   ('Quem paga', ['Os exames são custeados pela empresa, sem desconto do empregado (CLT, art. 168, e NR-7).'])],
  fontes=[('NR-7 (página oficial)', NR7), ('CLT, art. 168', clt('168'))], tags='aso exame admissional demissional periodico retorno nr-7 pcmso medicina do trabalho', cta='saude')

# ======================================================================
# REGRAS GERAIS
# ======================================================================
A('lei-do-comerciario', 'Lei do comerciário (Lei 12.790/2013): o que ela garante', 'Regras gerais',
  'Lei 12.790/2013', 'A lei dos comerciários trata de jornada, piso por convenção, anotação da função e cria o Dia do Comerciário em 30 de outubro.',
  'A Lei 12.790/2013 regulamenta a profissão de comerciário. Ela remete o piso salarial à convenção coletiva, exige a anotação da função na carteira e trata da jornada, hoje limitada também pela EC 141/2026.',
  ['Jornada de 8 horas por dia; a semana segue agora os limites da EC 141/2026 (art. 3º).', 'Turnos de revezamento de 6 horas são possíveis (art. 3º, § 2º).', 'Piso salarial fixado em convenção ou acordo coletivo (art. 4º).', 'Dia do Comerciário: 30 de outubro, que não é feriado por si só (art. 7º).'],
  [('Jornada', ['O art. 3º fixou a jornada normal do comerciário em 8 horas diárias e 44 semanais, que só podem ser alteradas por acordo ou convenção coletiva. Com a EC 141/2026, a semana passou a ter no máximo 42 horas desde 16/12/2026 e terá 40 horas a partir de 16/12/2027, porque a Constituição prevalece. Veja [[escala-5x2-jornada-42-horas|escala 5x2]].']),
   ('Piso e função', ['O piso salarial é definido em convenção ou acordo coletivo (art. 4º), respeitado o [[salario-minimo-2027|salário mínimo]]. A atividade ou função do comerciário deve ser anotada na carteira de trabalho (art. 2º).']),
   ('Dia do Comerciário', ['O art. 7º instituiu o Dia do Comerciário em 30 de outubro. A lei não criou feriado: a folga nesse dia depende da convenção coletiva ou de lei local. Veja [[feriados|feriados no comércio]].'])],
  fontes=[('Lei 12.790/2013', L12790)], tags='lei do comerciario 12790 comerciario piso dia do comerciario 30 de outubro', novo=True, pub=HOJE, cta='geral')

A('convencao-coletiva-x-lei', 'Convenção coletiva x lei: o que pode e o que não pode', 'Regras gerais',
  'CLT, arts. 611-A, 611-B e 620; EC 141/2026, art. 3º', 'A convenção prevalece sobre a lei em temas como banco de horas e intervalo, mas não pode reduzir direitos como FGTS, 13º e férias. Cláusulas contra a EC 141 perderam efeito.',
  'A convenção ou o acordo coletivo pode prevalecer sobre a lei em vários temas, mas há uma lista de direitos que não podem ser reduzidos. Desde 16/12/2026, cláusulas que vão contra a EC 141/2026 deixaram de valer.',
  ['Prevalece sobre a lei em temas do art. 611-A: banco de horas anual, intervalo de 30 minutos, troca de feriado, registro de jornada, entre outros.', 'Não pode reduzir direitos do art. 611-B: FGTS, 13º, férias, salário mínimo, licença-maternidade e outros.', 'O acordo coletivo da empresa prevalece sobre a convenção da categoria (art. 620).', 'Cláusulas incompatíveis com a EC 141/2026 perderam efeito em 16/12/2026 (art. 3º).'],
  [('O que pode', ['O art. 611-A lista temas em que a negociação coletiva prevalece sobre a lei, como pacto de jornada dentro dos limites constitucionais, banco de horas anual, intervalo mínimo de 30 minutos para jornadas acima de 6 horas, plano de cargos e salários, regulamento empresarial, teletrabalho, sobreaviso, trabalho intermitente, modalidade de registro de jornada, troca do dia de feriado e prêmios.']),
   ('O que não pode', ['O art. 611-B proíbe suprimir ou reduzir, entre outros: anotação na carteira, seguro-desemprego, FGTS, salário mínimo, 13º, adicional noturno, repouso semanal remunerado, férias com um terço, licença-maternidade de 120 dias, licença-paternidade, aviso prévio proporcional, normas de saúde e segurança e adicionais de atividades penosas, insalubres ou perigosas.']),
   ('O efeito da EC 141/2026', ['Pelo art. 3º da emenda, as cláusulas de convenções e acordos coletivos incompatíveis com a nova jornada e o novo repouso perderam eficácia dois meses depois da publicação, em 16/12/2026. Revise a convenção da sua categoria.'])],
  fontes=[('CLT, art. 611-A', clt('611a')), ('CLT, art. 611-B', clt('611b')), ('Emenda Constitucional 141/2026', EC141)], tags='convencao coletiva acordo coletivo negociado sobre legislado 611-a 611-b sindicato', cta='geral')

A('prescricao-trabalhista', 'Prescrição trabalhista: 5 anos e 2 anos', 'Regras gerais',
  'CF, art. 7º, XXIX; CLT, art. 11', 'O empregado pode cobrar os últimos 5 anos, desde que entre com a ação em até 2 anos depois do fim do contrato.',
  'O empregado pode cobrar na Justiça direitos dos últimos 5 anos, contados da data da ação, desde que entre com o processo em até 2 anos depois do fim do contrato.',
  ['Até 2 anos depois do fim do contrato para entrar com a ação.', 'Pode cobrar os últimos 5 anos, contados da data da ação.', 'Por isso, guarde documentos trabalhistas por pelo menos 5 anos.'],
  [('O que diz a lei', ['A Constituição (art. 7º, XXIX) e a CLT (art. 11) fixam o prazo de 5 anos para os créditos trabalhistas, até o limite de 2 anos após a extinção do contrato.']),
   ('Exemplo', ['Contrato encerrado em 15/03/2026: o ex-funcionário tem até 15/03/2028 para entrar com a ação. Se entrar em 01/03/2028, pode cobrar o que for devido a partir de 01/03/2023.']),
   ('Guarda de documentos', ['- Ponto, holerites, recibos de férias e 13º: pelo menos 5 anos, e mais 2 anos após o fim do contrato.', '- Documentos de saúde e segurança (ASO, laudos) têm prazos maiores nas normas regulamentadoras.'])],
  fontes=[('Constituição Federal, art. 7º, XXIX', CF), ('CLT, art. 11', clt('11'))], tags='prescricao 5 anos 2 anos processo trabalhista prazo guardar documentos', cta='geral')

A('lgpd-dados-dos-funcionarios', 'LGPD no RH: dados dos funcionários', 'Regras gerais',
  'Lei 13.709/2018 (LGPD), arts. 7º, 11, 37, 41, 46 e 48', 'A empresa trata dados de funcionários para cumprir a lei e o contrato. Biometria e saúde são dados sensíveis e pedem cuidado extra.',
  'O RH lida com muitos dados pessoais: documentos, endereço, conta bancária, atestados, biometria. A LGPD permite usar esses dados para cumprir a lei e o contrato, mas exige finalidade clara, segurança e acesso restrito.',
  ['Base legal para a maioria dos dados: cumprimento de obrigação legal e execução do contrato (art. 7º).', 'Biometria, saúde e filiação sindical são dados sensíveis (art. 11).', 'Exigências: segurança, acesso restrito e registro das operações (arts. 37 e 46).', 'Incidente de segurança relevante deve ser comunicado à ANPD e aos titulares (art. 48).'],
  [('Bases legais', ['O art. 7º lista as hipóteses em que dados pessoais podem ser tratados. No RH, as principais são o cumprimento de obrigação legal (eSocial, folha, FGTS) e a execução do contrato de trabalho. O consentimento não é a única base e, na relação de emprego, nem sempre é a melhor.']),
   ('Dados sensíveis', ['O art. 11 trata dos dados sensíveis, como biometria e saúde. Eles podem ser tratados para cumprir obrigação legal, para prevenir fraude na identificação (caso do ponto por biometria, com garantias) ou com consentimento específico e destacado, entre outras hipóteses do artigo.']),
   ('Boas práticas no RH', ['- Dê acesso aos atestados e laudos só a quem precisa.', '- Não compartilhe dados de funcionários em grupos de mensagem.', '- Informe ao funcionário quais dados são usados e para quê.', '- Use sistemas com controle de acesso e registro de quem viu o quê.', '- Tenha um canal para os pedidos dos titulares; a ANPD tem regras simplificadas para pequenas empresas.'])],
  fontes=[('Lei 13.709/2018 (LGPD)', L13709)], tags='lgpd dados pessoais funcionarios biometria dado sensivel anpd privacidade rh', cta='geral')

A('advertencia', 'Advertência: como aplicar do jeito certo', 'Regras gerais',
  'CLT, art. 2º (poder de direção do empregador)', 'A advertência vem do poder de direção da empresa. Deve ser imediata, proporcional, por escrito e com assinatura ou testemunhas.',
  'A CLT não detalha a advertência: ela vem do poder de direção do empregador. Bem aplicada, é a primeira etapa da gradação de penas e ajuda a provar uma eventual justa causa.',
  ['Base: poder de direção do empregador (CLT, art. 2º).', 'Deve ser logo depois da falta e proporcional a ela.', 'Por escrito, com descrição do fato e assinatura do empregado.', 'Se ele se recusar a assinar, duas testemunhas assinam.'],
  [('Gradação de penas', ['A prática trabalhista usa a sequência advertência verbal, advertência escrita, [[suspensao-disciplinar|suspensão]] e, por fim, [[justa-causa|justa causa]]. Faltas graves podem levar direto à justa causa; faltas leves pedem as etapas.']),
   ('Como redigir', ['- Descreva o fato com data, hora e local.', '- Cite a regra descumprida (regulamento, contrato ou CLT).', '- Não inclua ofensas nem julgamentos pessoais.', '- Entregue uma cópia ao funcionário.']),
   ('Erros comuns', ['- Advertir semanas depois da falta.', '- Punir duas vezes pelo mesmo fato.', '- Descontar salário como punição, o que a lei não permite.'])],
  fontes=[('CLT, art. 2º', clt('2'))], tags='advertencia escrita verbal punicao disciplina modelo', cta='geral')

A('suspensao-disciplinar', 'Suspensão disciplinar: até 30 dias', 'Regras gerais',
  'CLT, art. 474', 'A suspensão não pode passar de 30 dias seguidos; acima disso, vira dispensa sem justa causa. Os dias de suspensão não são pagos.',
  'A suspensão é uma punição mais grave que a advertência: o funcionário fica sem trabalhar e sem receber pelos dias de suspensão. A lei limita a 30 dias seguidos.',
  ['Máximo de 30 dias consecutivos (art. 474).', 'Mais de 30 dias: equivale a dispensa sem justa causa.', 'Os dias suspensos não são pagos e podem afetar o DSR da semana.', 'Deve ser por escrito, imediata e proporcional.'],
  [('O que diz a lei', ['O art. 474 diz que a suspensão do empregado por mais de 30 dias consecutivos importa na rescisão injusta do contrato.']),
   ('Na prática', ['Suspensões de 1 a 3 dias são as mais comuns. Use quando já houve [[advertencia|advertência]] pelo mesmo tipo de falta ou quando a falta é mais séria, mas não chega à [[justa-causa|justa causa]].'])],
  fontes=[('CLT, art. 474', clt('474'))], tags='suspensao disciplinar 30 dias punicao gancho', cta='geral')

A('uniforme', 'Uniforme: quem define e quem lava', 'Regras gerais',
  'CLT, art. 456-A', 'A empresa define o padrão de vestimenta e pode incluir logomarcas. A lavagem é do empregado, salvo se exigir produtos ou procedimentos especiais.',
  'A empresa pode definir o padrão de vestimenta, inclusive com logomarcas próprias ou de parceiros. A lavagem do uniforme fica com o funcionário, salvo quando exige cuidados diferentes dos usados em roupas comuns.',
  ['O empregador define o padrão de vestimenta (art. 456-A).', 'Pode incluir logomarcas da empresa ou de parceiros.', 'Lavagem é do empregado, salvo se exigir produtos ou procedimentos especiais (parágrafo único).', 'Uniforme obrigatório é fornecido pela empresa, sem desconto.'],
  [('O que diz a lei', ['Pelo art. 456-A, cabe ao empregador definir o padrão de vestimenta no meio ambiente laboral, sendo lícita a inclusão de logomarcas. O parágrafo único diz que a higienização do uniforme é de responsabilidade do trabalhador, salvo nas hipóteses em que forem necessários procedimentos ou produtos diferentes dos utilizados para a higienização das vestimentas de uso comum.']),
   ('Troca de roupa', ['Se a troca de uniforme é obrigatória na empresa, o tempo de troca conta como jornada. Veja [[tempo-que-nao-conta-como-jornada|tempo que não conta como jornada]].'])],
  fontes=[('CLT, art. 456-A', clt('456a'))], tags='uniforme vestimenta lavagem logomarca desconto', cta='geral')
