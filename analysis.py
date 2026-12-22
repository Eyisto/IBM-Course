import pandas as pd,sqlite3
from sklearn.model_selection import train_test_split,GridSearchCV,StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix
base='https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/'
from pathlib import Path
def read(name):
    return pd.read_csv(Path(name).name if Path(Path(name).name).is_file() else base+name)
df=read('datasets/dataset_part_2.csv')
db=sqlite3.connect(':memory:')
a=read('labs/module_2/data/Spacex.csv').dropna(subset=['Launch_Site'])
a.to_sql('flights',db,index=False)
queries=["SELECT DISTINCT Launch_Site FROM flights",
"SELECT Date, Launch_Site, Payload FROM flights WHERE Launch_Site LIKE 'CCA%' ORDER BY Date LIMIT 5",
"SELECT SUM(PAYLOAD_MASS__KG_) FROM flights WHERE Customer LIKE '%NASA%'",
"SELECT AVG(PAYLOAD_MASS__KG_) FROM flights WHERE Booster_Version LIKE 'F9 v1.1%'",
"SELECT MIN(Date) FROM flights WHERE Landing_Outcome='Success (ground pad)'",
"SELECT Booster_Version FROM flights WHERE Landing_Outcome='Success (drone ship)' AND PAYLOAD_MASS__KG_>4000 AND PAYLOAD_MASS__KG_<6000",
"SELECT TRIM(Mission_Outcome), COUNT(*) FROM flights GROUP BY 1",
"SELECT DISTINCT Booster_Version FROM flights WHERE PAYLOAD_MASS__KG_=(SELECT MAX(PAYLOAD_MASS__KG_) FROM flights)",
"SELECT Date, Booster_Version, Launch_Site FROM flights WHERE Date LIKE '2015%' AND Landing_Outcome='Failure (drone ship)'",
"SELECT TRIM(Landing_Outcome), COUNT(*) FROM flights WHERE Date BETWEEN '2010-06-04' AND '2017-03-20' GROUP BY 1 ORDER BY 2 DESC"]
for q in queries:print(db.execute(q).fetchall())
print(a.PAYLOAD_MASS__KG_.max(),a[a.Customer=='NASA (CRS)'].PAYLOAD_MASS__KG_.sum(),df.groupby(df.Date.str[:4]).Class.agg(['size','sum']))
X=read('datasets/dataset_part_3.csv').drop(columns=['ReusedCount'])
train,test,y,z=train_test_split(X,df.Class,test_size=.2,stratify=df.Class,random_state=42)
models=[(LogisticRegression(max_iter=2000),'alpha',[100,10,1,.1]),(SVC(),'C',[.1,1,10,100]),(DecisionTreeClassifier(random_state=42),'max_depth',[2,3,4,5,None]),(KNeighborsClassifier(),'n_neighbors',[3,5,7,9])]
scores=[]
for model,param,grid in models:
    pipe=make_pipeline(StandardScaler(),model)
    cv=GridSearchCV(pipe,{pipe.steps[-1][0]+'__'+param:grid},cv=StratifiedKFold(5,shuffle=True,random_state=42))
    cv.fit(train,y)
    scores.append(cv.score(test,z))
    if isinstance(model,DecisionTreeClassifier):
        tree_matrix=confusion_matrix(z,cv.predict(test))
    print(cv.best_params_,cv.best_score_,cv.score(test,z),confusion_matrix(z,cv.predict(test)))
print(X.shape)
