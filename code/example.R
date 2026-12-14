model <- lm(outcome ~ treatment + age, data = study)
summary(model)
