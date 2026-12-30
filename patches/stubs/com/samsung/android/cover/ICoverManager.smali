.class public interface abstract Lcom/samsung/android/cover/ICoverManager;
.super Ljava/lang/Object;


.method public abstract getCoverState()Lcom/samsung/android/cover/CoverState;
.end method

.method public abstract registerCallback(Landroid/os/IBinder;Landroid/content/ComponentName;)V
.end method

.method public abstract registerListenerCallback(Landroid/os/IBinder;Landroid/content/ComponentName;I)V
.end method

.method public abstract sendDataToCover(I[B)V
.end method

.method public abstract unregisterCallback(Landroid/os/IBinder;)Z
.end method
