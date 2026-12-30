.class public Lcom/samsung/android/allshare/ERROR;
.super Ljava/lang/Object;
.field public static CONTENT_NOT_AVAILABLE:Lcom/samsung/android/allshare/ERROR;
.field public static FAIL:Lcom/samsung/android/allshare/ERROR;
.field public static INVALID_ARGUMENT:Lcom/samsung/android/allshare/ERROR;
.field public static INVALID_DEVICE:Lcom/samsung/android/allshare/ERROR;
.field public static INVALID_STATE:Lcom/samsung/android/allshare/ERROR;
.field public static ITEM_NOT_EXIST:Lcom/samsung/android/allshare/ERROR;
.field public static NETWORK_NOT_AVAILABLE:Lcom/samsung/android/allshare/ERROR;
.field public static PERMISSION_NOT_ALLOWED:Lcom/samsung/android/allshare/ERROR;
.field public static SUCCESS:Lcom/samsung/android/allshare/ERROR;

.method static constructor <clinit>()V
    .locals 1
    new-instance v0, Lcom/samsung/android/allshare/ERROR;
    invoke-direct {v0}, Lcom/samsung/android/allshare/ERROR;-><init>()V
    sput-object v0, Lcom/samsung/android/allshare/ERROR;->FAIL:Lcom/samsung/android/allshare/ERROR;
    new-instance v0, Lcom/samsung/android/allshare/ERROR;
    invoke-direct {v0}, Lcom/samsung/android/allshare/ERROR;-><init>()V
    sput-object v0, Lcom/samsung/android/allshare/ERROR;->ITEM_NOT_EXIST:Lcom/samsung/android/allshare/ERROR;
    new-instance v0, Lcom/samsung/android/allshare/ERROR;
    invoke-direct {v0}, Lcom/samsung/android/allshare/ERROR;-><init>()V
    sput-object v0, Lcom/samsung/android/allshare/ERROR;->INVALID_ARGUMENT:Lcom/samsung/android/allshare/ERROR;
    new-instance v0, Lcom/samsung/android/allshare/ERROR;
    invoke-direct {v0}, Lcom/samsung/android/allshare/ERROR;-><init>()V
    sput-object v0, Lcom/samsung/android/allshare/ERROR;->INVALID_STATE:Lcom/samsung/android/allshare/ERROR;
    new-instance v0, Lcom/samsung/android/allshare/ERROR;
    invoke-direct {v0}, Lcom/samsung/android/allshare/ERROR;-><init>()V
    sput-object v0, Lcom/samsung/android/allshare/ERROR;->NETWORK_NOT_AVAILABLE:Lcom/samsung/android/allshare/ERROR;
    new-instance v0, Lcom/samsung/android/allshare/ERROR;
    invoke-direct {v0}, Lcom/samsung/android/allshare/ERROR;-><init>()V
    sput-object v0, Lcom/samsung/android/allshare/ERROR;->INVALID_DEVICE:Lcom/samsung/android/allshare/ERROR;
    new-instance v0, Lcom/samsung/android/allshare/ERROR;
    invoke-direct {v0}, Lcom/samsung/android/allshare/ERROR;-><init>()V
    sput-object v0, Lcom/samsung/android/allshare/ERROR;->CONTENT_NOT_AVAILABLE:Lcom/samsung/android/allshare/ERROR;
    new-instance v0, Lcom/samsung/android/allshare/ERROR;
    invoke-direct {v0}, Lcom/samsung/android/allshare/ERROR;-><init>()V
    sput-object v0, Lcom/samsung/android/allshare/ERROR;->PERMISSION_NOT_ALLOWED:Lcom/samsung/android/allshare/ERROR;
    new-instance v0, Lcom/samsung/android/allshare/ERROR;
    invoke-direct {v0}, Lcom/samsung/android/allshare/ERROR;-><init>()V
    sput-object v0, Lcom/samsung/android/allshare/ERROR;->SUCCESS:Lcom/samsung/android/allshare/ERROR;
    return-void
.end method

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public ordinal()I
    .locals 2
    const/4 v0, 0x0
    return v0
.end method

.method public static values()[Lcom/samsung/android/allshare/ERROR;
    .locals 2
    const/4 v0, 0x0
    return-object v0
.end method
