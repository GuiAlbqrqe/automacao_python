from core.driver import criar_driver


## Faz uma configuração ANTES de cada cenário
def before_scenario(context, scenario):
    ## Configuração: abrir o navegador
    context.driver = criar_driver()

## Faz uma configuração DEPOIS de cada cenário
def after_scenario(context, scenario):
    ## Configuração: fechar o navegador
    context.driver.quit()