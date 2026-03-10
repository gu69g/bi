head(iris)
obj<-na.omit(iris)
obj
obj$Species<-NULL
kc<-kmeans(obj,3)
print(kc)
library(cluster)
clusplot(obj,kc$cluster)