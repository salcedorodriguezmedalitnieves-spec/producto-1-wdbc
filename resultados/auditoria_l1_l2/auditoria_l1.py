import numpy as np
import pandas as pd
import sklearn
from sklearn.model_selection import train_test_split, StratifiedKFold, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, accuracy_score, balanced_accuracy_score, f1_score, confusion_matrix
from pathlib import Path
import warnings
warnings.filterwarnings('ignore', category=FutureWarning)
BASE = Path(__file__).resolve().parent
# El CSV se encuentra en datos/ de la raíz del repositorio.
df = pd.read_csv(BASE.parent.parent / 'datos' / 'datos_wdbc.csv')
X = df.drop(columns='diagnostico'); y = df['diagnostico'].astype(int)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=.2, random_state=2026, stratify=y)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=2026)
num_cols = X.select_dtypes(include='number').columns.tolist()
cat_cols = [c for c in X if c not in num_cols]
def preprocesador():
    return ColumnTransformer([
        ('num', Pipeline([('imputar', SimpleImputer(strategy='median')), ('escalar', StandardScaler())]), num_cols),
        ('cat', Pipeline([('imputar', SimpleImputer(strategy='most_frequent')), ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))]), cat_cols)])
rows=[]; coefs=[]; foldrows=[]
for name, model in [('Logística L1', LogisticRegression(l1_ratio=1.0, solver='liblinear', max_iter=5000, random_state=2026)), ('Logística L2 (plantilla)', LogisticRegression(max_iter=5000)), ('Logística L2 (liblinear, control)', LogisticRegression(l1_ratio=0.0, solver='liblinear', max_iter=5000, random_state=2026))]:
    p=Pipeline([('prep',preprocesador()),('modelo',model)])
    b=GridSearchCV(p,{'modelo__C':np.logspace(-3,3,13)},cv=cv,scoring='roc_auc',n_jobs=1,error_score='raise').fit(X_tr,y_tr)
    pred=b.predict(X_te); score=b.decision_function(X_te); res=b.cv_results_; ix=b.best_index_; coef=b.best_estimator_.named_steps['modelo'].coef_.ravel(); tn,fp,fn,tp=confusion_matrix(y_te,pred,labels=[0,1]).ravel()
    rows.append({'Modelo':name,'C':b.best_params_['modelo__C'],'CV media':b.best_score_,'CV desv. est.':res['std_test_score'][ix],'AUC prueba':roc_auc_score(y_te,score),'Exactitud':accuracy_score(y_te,pred),'Exactitud balanceada':balanced_accuracy_score(y_te,pred),'F1 macro':f1_score(y_te,pred,average='macro'),'Sensibilidad':tp/(tp+fn),'Especificidad':tn/(tn+fp),'TN':tn,'FP':fp,'FN':fn,'TP':tp,'Coeficientes no nulos':np.count_nonzero(coef)})
    for i in range(5): foldrows.append({'Modelo':name,'Fold':i+1,'AUC':res[f'split{i}_test_score'][ix]})
    for col,val in zip(num_cols,coef): coefs.append({'Modelo':name,'Variable':col,'Coeficiente':val,'Abs':abs(val)})
print('sklearn',sklearn.__version__,'split',X_tr.shape,X_te.shape,'class test',y_te.value_counts().to_dict())
r=pd.DataFrame(rows); print(r.to_string(index=False)); r.to_csv(BASE/'auditoria_l1_l2.csv',index=False)
c=pd.DataFrame(coefs); c.to_csv(BASE/'auditoria_coeficientes.csv',index=False); print(c[c.Modelo=='Logística L1'].sort_values('Abs',ascending=False).head(10).to_string(index=False))
pd.DataFrame(foldrows).to_csv(BASE/'auditoria_folds.csv',index=False)
