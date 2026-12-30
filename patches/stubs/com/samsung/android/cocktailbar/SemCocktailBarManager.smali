.class public Lcom/samsung/android/cocktailbar/SemCocktailBarManager;
.super Ljava/lang/Object;

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public closeCocktail(I)V
    .locals 2
    return-void
.end method

.method public disableCocktail(Landroid/content/ComponentName;)V
    .locals 2
    return-void
.end method

.method public getCocktailBarWindowType()I
    .locals 2
    const/4 v0, 0x0
    return v0
.end method

.method public getCocktailIds(Landroid/content/ComponentName;)[I
    .locals 2
    const/4 v0, 0x0
    return-object v0
.end method

.method public static getInstance(Landroid/content/Context;)Lcom/samsung/android/cocktailbar/SemCocktailBarManager;
    .locals 2
    new-instance v0, Lcom/samsung/android/cocktailbar/SemCocktailBarManager;
    invoke-direct {v0}, Lcom/samsung/android/cocktailbar/SemCocktailBarManager;-><init>()V
    return-object v0
.end method

.method public isCocktailEnabled(Landroid/content/ComponentName;)Z
    .locals 2
    const/4 v0, 0x0
    return v0
.end method

.method public notifyCocktailViewDataChanged(II)V
    .locals 2
    return-void
.end method

.method public showCocktail(I)V
    .locals 2
    return-void
.end method

.method public updateCocktail(IIILandroid/widget/RemoteViews;Landroid/widget/RemoteViews;)V
    .locals 2
    return-void
.end method

.method public updateCocktailView(ILandroid/widget/RemoteViews;)V
    .locals 2
    return-void
.end method
