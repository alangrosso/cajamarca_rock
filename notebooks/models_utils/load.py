import os
import pandas as pd

def verify_directory():
    PATH_NB = os.path.join(os.getcwd(), '')
    print('Directorio Actual: ', PATH_NB)
    
    PATH_ROOT = os.path.join(PATH_NB, '..')
    os.chdir(PATH_ROOT)
    PATH_TRAIN = os.path.join(os.getcwd(), '')
    print('Directorio del Proyecto: ', PATH_TRAIN)

    if not os.path.isdir(os.path.join(PATH_TRAIN, 'data')):
        try:
            os.mkdir(os.path.join(PATH_TRAIN, 'data')) 
            print('Se ha creado el Directorio: ', 'data')
        except FileExistsError:
            pass
    else:
        print(f'El Directorio DATA ya existe')

    if not os.path.isdir(os.path.join(PATH_TRAIN, 'reports', 'figures')):
        try:
            os.mkdir(os.path.join(PATH_TRAIN, 'reports', 'figures')) 
            print('Se ha creado el Directorio: ', 'reports/figures')
        except FileExistsError:
            pass
    else:
        print(f'El Directorio FIGURES ya existe')

    if not os.path.isdir(os.path.join(PATH_TRAIN, 'models')):
        try:
            os.mkdir(os.path.join(PATH_TRAIN, 'models')) 
            print('Se ha creado el Directorio: ', 'models')
        except FileExistsError:
            pass
    else:
        print(f'El Directorio MODELS ya existe')

    if not os.path.isdir(os.path.join(PATH_TRAIN, 'data', 'variables')):
        try:
            os.mkdir(os.path.join(PATH_TRAIN, 'data', 'variables')) 
            print('Se ha creado el Directorio: ', 'data/variables')
        except FileExistsError:
            pass
    else:
        print(f'El Directorio VARIABLES ya existe')

    os.chdir(PATH_NB)

def setup_paths():
    PATH_NB = os.path.join(os.getcwd(), '')
    print('Directorio Notebooks: ', PATH_NB)
    
    PATH_ROOT = os.path.join(PATH_NB, '..')
    os.chdir(PATH_ROOT)
    PATH_TRAIN = os.path.join(os.getcwd(), '')
    print('Directorio del Proyecto: ', PATH_TRAIN)
    
    PATH_DATA = os.path.join(PATH_TRAIN, 'data')
    print('Directorio Data: ', PATH_DATA)

    PATH_FIGURES = os.path.join(PATH_TRAIN, 'reports', 'figures')
    print('Directorio Imagenes: ', PATH_FIGURES)

    PATH_MODELS = os.path.join(PATH_TRAIN, 'models')
    print('Directorio Modelos: ', PATH_MODELS)

    PATH_VARIABLES = os.path.join(PATH_TRAIN, 'data', 'variables')
    print('Directorio Variables: ', PATH_VARIABLES)
    
    os.chdir(PATH_NB)
    
    return PATH_NB, PATH_TRAIN, PATH_DATA, PATH_FIGURES, PATH_MODELS, PATH_VARIABLES

def import_paths():
    PATH_ACTUAL = os.path.join(os.getcwd(), '') # Obtener el directorio actual
    PATH_ROOT = os.path.join(PATH_ACTUAL, '..')  # Subir un nivel
    os.chdir(PATH_ROOT)
    PATH_VARS = os.path.join(PATH_ROOT, 'data', 'variables')  # Formar la nueva ruta
    
    # Importar
    temp = pd.read_csv(os.path.join(PATH_VARS, 'paths.csv'))
    
    # Generar Paths
    PATH_NB         = temp[temp['Nombre']=='notebooks']['Path'].to_list()[0]
    PATH_TRAIN      = temp[temp['Nombre']=='train']['Path'].to_list()[0]
    PATH_DATA       = temp[temp['Nombre']=='data']['Path'].to_list()[0]
    PATH_FIGURES    = temp[temp['Nombre']=='figures']['Path'].to_list()[0]
    PATH_MODELS     = temp[temp['Nombre']=='models']['Path'].to_list()[0]
    PATH_VARIABLES  = temp[temp['Nombre']=='variables']['Path'].to_list()[0]
    PATH_ENV        = temp[temp['Nombre']=='env']['Path'].to_list()[0]
    
    os.chdir(PATH_ACTUAL)
    
    return PATH_NB, PATH_TRAIN, PATH_DATA, PATH_FIGURES, PATH_MODELS, PATH_VARIABLES, PATH_ENV