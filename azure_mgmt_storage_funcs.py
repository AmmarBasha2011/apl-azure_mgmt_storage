"""مولّد تلقائياً — مكتبة azure_mgmt_storage لـ APL.

إدارة التخزين في أزور.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية azure.mgmt.storage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AZURE_MGMT_STORAGE_FUNCS = {
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_IP_رول": "azure.mgmt.storage.types.IPRule",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_آخر_اكسيس_وقت_تراكينج_بوليسي": "azure.mgmt.storage.types.LastAccessTimeTrackingPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_احذف_ريتينتيون_بوليسي": "azure.mgmt.storage.types.DeleteRetentionPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ادفانسيد_بلاتفورم_ميتريكس_رول": "azure.mgmt.storage.types.AdvancedPlatformMetricsRule",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ادفانسيد_بلاتفورم_ميتريكس_رول_إعداد": "azure.mgmt.storage.types.AdvancedPlatformMetricsRuleConfig",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ادفانسيد_بلاتفورم_ميتريكس_رول_بروبيرتيس": "azure.mgmt.storage.types.AdvancedPlatformMetricsRuleProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ازور_فيليس_يدينتيتي_باسيد_اوثينتيكاتيون": "azure.mgmt.storage.types.AzureFilesIdentityBasedAuthentication",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_اكاونت_ساس_باراميتيرس": "azure.mgmt.storage.types.AccountSasParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_اكاونت_يموتابيليتي_بوليسي_بروبيرتيس": "azure.mgmt.storage.types.AccountImmutabilityPolicyProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_اكتيف_ديريكتوري_بروبيرتيس": "azure.mgmt.storage.types.ActiveDirectoryProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_اكسيس_بوليسي": "azure.mgmt.storage.types.AccessPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بروتوكول_سيتينجس": "azure.mgmt.storage.types.ProtocolSettings",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بروتيكتيد_ألحق_وريتيس_هيستوري": "azure.mgmt.storage.types.ProtectedAppendWritesHistory",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بروكسي_ريساورك": "azure.mgmt.storage.types.ProxyResource",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بريفات_لينك_سيرفيك_كونيكتيون_حالة": "azure.mgmt.storage.types.PrivateLinkServiceConnectionState",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بريفات_يندبوينت": "azure.mgmt.storage.types.PrivateEndpoint",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بريفات_يندبوينت_كونيكتيون": "azure.mgmt.storage.types.PrivateEndpointConnection",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بريفات_يندبوينت_كونيكتيون_بروبيرتيس": "azure.mgmt.storage.types.PrivateEndpointConnectionProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلاسيمينت": "azure.mgmt.storage.types.Placement",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_ازور_نيت_اب_فيليس_ساورك_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointAzureNetAppFilesSourceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_ازور_نيت_اب_فيليس_ساورك_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointAzureNetAppFilesSourcePropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_اكسيس_مفتاح_اوث_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointAccessKeyAuthProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_اكسيس_مفتاح_اوث_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointAccessKeyAuthPropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_بروبوسيد_كونيكتيون_تيست_ريكويست": "azure.mgmt.storage.types.BlobAccessPointProposedConnectionTestRequest",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_بريفات_لينك_كونيكتيون_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointPrivateLinkConnectionProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_بريفات_لينك_كونيكتيون_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointPrivateLinkConnectionPropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_جينيريك_S_3_ساورك_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointGenericS3SourceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_جينيريك_S_3_ساورك_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointGenericS3SourcePropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_ديل_واحد_فس_ساورك_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointDellOneFsSourceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_ديل_واحد_فس_ساورك_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointDellOneFsSourcePropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_كومفاولت_ساورك_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointCommvaultSourceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_كومفاولت_ساورك_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointCommvaultSourcePropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_كومولو_ساورك_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointQumuloSourceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_كومولو_ساورك_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointQumuloSourcePropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_كونفيجوراتيون": "azure.mgmt.storage.types.BlobAccessPointConfiguration",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_كونفيجوراتيون_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointConfigurationProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_كونفيجوراتيون_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointConfigurationPropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_كونفيجوراتيون_حدّث": "azure.mgmt.storage.types.BlobAccessPointConfigurationUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_كونفيجوراتيون_كونيكتيون": "azure.mgmt.storage.types.BlobAccessPointConfigurationConnection",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_كونيكتيون_تيست_ريكويست": "azure.mgmt.storage.types.BlobAccessPointConnectionTestRequest",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_ناسوني_ساورك_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointNasuniSourceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_ناسوني_ساورك_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointNasuniSourcePropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_نيت_اب_ونتاب_ساورك_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointNetAppOntapSourceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_نيت_اب_ونتاب_ساورك_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointNetAppOntapSourcePropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_يندبوينت_كونيكتيون_بروبيرتيس": "azure.mgmt.storage.types.BlobAccessPointEndpointConnectionProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_اكسيس_بوينت_يندبوينت_كونيكتيون_بروبيرتيس_حدّث": "azure.mgmt.storage.types.BlobAccessPointEndpointConnectionPropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_ريستور_باراميتيرس": "azure.mgmt.storage.types.BlobRestoreParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_ريستور_مدى": "azure.mgmt.storage.types.BlobRestoreRange",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_سيرفيك_بروبيرتيس": "azure.mgmt.storage.types.BlobServiceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_سيرفيك_بروبيرتيس_بروبيرتيس": "azure.mgmt.storage.types.BlobServicePropertiesProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_كونتينير": "azure.mgmt.storage.types.BlobContainer",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_ينفينتوري_بوليسي": "azure.mgmt.storage.types.BlobInventoryPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_ينفينتوري_بوليسي_بروبيرتيس": "azure.mgmt.storage.types.BlobInventoryPolicyProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_ينفينتوري_بوليسي_ديفينيتيون": "azure.mgmt.storage.types.BlobInventoryPolicyDefinition",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_ينفينتوري_بوليسي_رول": "azure.mgmt.storage.types.BlobInventoryPolicyRule",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_ينفينتوري_بوليسي_ستشيما": "azure.mgmt.storage.types.BlobInventoryPolicySchema",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_ينفينتوري_بوليسي_صفّي": "azure.mgmt.storage.types.BlobInventoryPolicyFilter",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بلوب_ينفينتوري_كريتيون_وقت": "azure.mgmt.storage.types.BlobInventoryCreationTime",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بيانات_شار": "azure.mgmt.storage.types.DataShare",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بيانات_شار_حدّث": "azure.mgmt.storage.types.DataShareUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بيانات_شار_ساورك": "azure.mgmt.storage.types.DataShareSource",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بيانات_شار_ساورك_حدّث": "azure.mgmt.storage.types.DataShareSourceUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بيانات_شار_كونيكتيون": "azure.mgmt.storage.types.DataShareConnection",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_بيرميسيون_سكوب": "azure.mgmt.storage.types.PermissionScope",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تابل": "azure.mgmt.storage.types.Table",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تابل_اكسيس_بوليسي": "azure.mgmt.storage.types.TableAccessPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تابل_بروبيرتيس": "azure.mgmt.storage.types.TableProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تابل_سيجنيد_يدينتيفير": "azure.mgmt.storage.types.TableSignedIdentifier",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تابل_سيرفيك_بروبيرتيس": "azure.mgmt.storage.types.TableServiceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تابل_سيرفيك_بروبيرتيس_بروبيرتيس": "azure.mgmt.storage.types.TableServicePropertiesProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تاج_بروبيرتي": "azure.mgmt.storage.types.TagProperty",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تاج_صفّي": "azure.mgmt.storage.types.TagFilter",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تاريخ_بعد_كريتيون": "azure.mgmt.storage.types.DateAfterCreation",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تاريخ_بعد_موديفيكاتيون": "azure.mgmt.storage.types.DateAfterModification",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تراكيد_ريساورك": "azure.mgmt.storage.types.TrackedResource",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تراكيد_ريساورك_حدّث": "azure.mgmt.storage.types.TrackedResourceUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تريجير_باراميتيرس": "azure.mgmt.storage.types.TriggerParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تريجير_باراميتيرس_حدّث": "azure.mgmt.storage.types.TriggerParametersUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تشانج_فيد": "azure.mgmt.storage.types.ChangeFeed",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_توربو_تير": "azure.mgmt.storage.types.TurboTier",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_تيست_يكسيستينج_كونيكتيون_ريكويست": "azure.mgmt.storage.types.TestExistingConnectionRequest",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_جيو_بريوريتي_ريبليكاتيون_ستاتوس": "azure.mgmt.storage.types.GeoPriorityReplicationStatus",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_حدّث_هيستوري_بروبيرتي": "azure.mgmt.storage.types.UpdateHistoryProperty",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_دوال_ستاك_يندبوينت_بريفيرينك": "azure.mgmt.storage.types.DualStackEndpointPreference",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ديليتيد_شار": "azure.mgmt.storage.types.DeletedShare",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_راوتينج_بريفيرينك": "azure.mgmt.storage.types.RoutingPreference",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ريساورك_اكسيس_رول": "azure.mgmt.storage.types.ResourceAccessRule",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ريساورك_اوتو_جينيراتيد": "azure.mgmt.storage.types.ResourceAutoGenerated",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ريستور_بوليسي_بروبيرتيس": "azure.mgmt.storage.types.RestorePolicyProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ساس_بوليسي": "azure.mgmt.storage.types.SasPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستاتيك_ويبسيت": "azure.mgmt.storage.types.StaticWebsite",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_اكاونت_إنشاء_باراميتيرس": "azure.mgmt.storage.types.StorageAccountCreateParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_اكاونت_بروبيرتيس_إنشاء_باراميتيرس": "azure.mgmt.storage.types.StorageAccountPropertiesCreateParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_اكاونت_بروبيرتيس_حدّث_باراميتيرس": "azure.mgmt.storage.types.StorageAccountPropertiesUpdateParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_اكاونت_تشيك_اسم_افيلابيليتي_باراميتيرس": "azure.mgmt.storage.types.StorageAccountCheckNameAvailabilityParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_اكاونت_حدّث_باراميتيرس": "azure.mgmt.storage.types.StorageAccountUpdateParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_اكاونت_ريجينيرات_مفتاح_باراميتيرس": "azure.mgmt.storage.types.StorageAccountRegenerateKeyParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_اكاونت_شاريد_مفتاح_اكسيس_بروبيرتيس": "azure.mgmt.storage.types.StorageAccountSharedKeyAccessProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_اكاونت_ميجراتيون": "azure.mgmt.storage.types.StorageAccountMigration",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_اكاونت_ميجراتيون_بروبيرتيس": "azure.mgmt.storage.types.StorageAccountMigrationProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_اكاونت_ينكريبتيون": "azure.mgmt.storage.types.StorageAccountEncryption",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_بيانات_شار_اسيت": "azure.mgmt.storage.types.StorageDataShareAsset",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_بيانات_شار_اكسيس_بوليسي": "azure.mgmt.storage.types.StorageDataShareAccessPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_بيانات_شار_بروبيرتيس": "azure.mgmt.storage.types.StorageDataShareProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_بيانات_شار_بروبيرتيس_حدّث": "azure.mgmt.storage.types.StorageDataSharePropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_بيانات_كولابوراتيون_بوليسي_بروبيرتيس": "azure.mgmt.storage.types.StorageDataCollaborationPolicyProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_تاسك_اسيجنمينت": "azure.mgmt.storage.types.StorageTaskAssignment",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_تاسك_اسيجنمينت_بروبيرتيس": "azure.mgmt.storage.types.StorageTaskAssignmentProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_تاسك_اسيجنمينت_حدّث_باراميتيرس": "azure.mgmt.storage.types.StorageTaskAssignmentUpdateParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_تاسك_اسيجنمينت_حدّث_بروبيرتيس": "azure.mgmt.storage.types.StorageTaskAssignmentUpdateProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_تاسك_اسيجنمينت_حدّث_ريبورت": "azure.mgmt.storage.types.StorageTaskAssignmentUpdateReport",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_تاسك_اسيجنمينت_حدّث_يكسيكوتيون_كونتيكست": "azure.mgmt.storage.types.StorageTaskAssignmentUpdateExecutionContext",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_تاسك_اسيجنمينت_ريبورت": "azure.mgmt.storage.types.StorageTaskAssignmentReport",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_تاسك_اسيجنمينت_يكسيكوتيون_كونتيكست": "azure.mgmt.storage.types.StorageTaskAssignmentExecutionContext",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_تاسك_ريبورت_بروبيرتيس": "azure.mgmt.storage.types.StorageTaskReportProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_كونيكتور_بروبيرتيس": "azure.mgmt.storage.types.StorageConnectorProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_كونيكتور_بروبيرتيس_حدّث": "azure.mgmt.storage.types.StorageConnectorPropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ستوراج_كويوي": "azure.mgmt.storage.types.StorageQueue",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_سش_بوبليك_مفتاح": "azure.mgmt.storage.types.SshPublicKey",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_سكو": "azure.mgmt.storage.types.Sku",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_سمب_O_اوث_سيتينجس": "azure.mgmt.storage.types.SmbOAuthSettings",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_سمب_سيتينج": "azure.mgmt.storage.types.SmbSetting",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_سيجنيد_يدينتيفير": "azure.mgmt.storage.types.SignedIdentifier",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_سيرفيك_ساس_باراميتيرس": "azure.mgmt.storage.types.ServiceSasParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_سيرفيك_شاريد_مفتاح_اكسيس_بروبيرتيس": "azure.mgmt.storage.types.ServiceSharedKeyAccessProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_سيستيم_بيانات": "azure.mgmt.storage.types.SystemData",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_فيرتوال_نيتورك_رول": "azure.mgmt.storage.types.VirtualNetworkRule",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كورس_رول": "azure.mgmt.storage.types.CorsRule",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كورس_روليس": "azure.mgmt.storage.types.CorsRules",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كوستوم_دومين": "azure.mgmt.storage.types.CustomDomain",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كوستومير_ماناجيد_مفتاح_ينكريبتيون": "azure.mgmt.storage.types.CustomerManagedKeyEncryption",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونتيكست_ذاكرة_مؤقتة": "azure.mgmt.storage.types.ContextCache",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونتيكست_ذاكرة_مؤقتة_بروبيرتيس": "azure.mgmt.storage.types.ContextCacheProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونتيكست_ذاكرة_مؤقتة_بروبيرتيس_حدّث": "azure.mgmt.storage.types.ContextCachePropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونتيكست_ذاكرة_مؤقتة_تشيك_اسم_افيلابيليتي_باراميتيرس": "azure.mgmt.storage.types.ContextCacheCheckNameAvailabilityParameters",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونتيكست_ذاكرة_مؤقتة_حدّث": "azure.mgmt.storage.types.ContextCacheUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونتيكست_ذاكرة_مؤقتة_كونتينير": "azure.mgmt.storage.types.ContextCacheContainer",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونتيكست_ذاكرة_مؤقتة_كونتينير_بروبيرتيس": "azure.mgmt.storage.types.ContextCacheContainerProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونتيكست_ذاكرة_مؤقتة_كونتينير_بروبيرتيس_حدّث": "azure.mgmt.storage.types.ContextCacheContainerPropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونتيكست_ذاكرة_مؤقتة_كونتينير_حدّث": "azure.mgmt.storage.types.ContextCacheContainerUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونتينير_بروبيرتيس": "azure.mgmt.storage.types.ContainerProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونيكتور": "azure.mgmt.storage.types.Connector",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كونيكتور_حدّث": "azure.mgmt.storage.types.ConnectorUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كويوي_بروبيرتيس": "azure.mgmt.storage.types.QueueProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كويوي_سيرفيك_بروبيرتيس": "azure.mgmt.storage.types.QueueServiceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_كويوي_سيرفيك_بروبيرتيس_بروبيرتيس": "azure.mgmt.storage.types.QueueServicePropertiesProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_لوكال_وسير": "azure.mgmt.storage.types.LocalUser",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_لوكال_وسير_بروبيرتيس": "azure.mgmt.storage.types.LocalUserProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ليجال_هولد": "azure.mgmt.storage.types.LegalHold",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ليجال_هولد_بروبيرتيس": "azure.mgmt.storage.types.LegalHoldProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ليس_شار_ريكويست": "azure.mgmt.storage.types.LeaseShareRequest",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ليس_كونتينير_ريكويست": "azure.mgmt.storage.types.LeaseContainerRequest",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيد_سيرفيك_يدينتيتي": "azure.mgmt.storage.types.ManagedServiceIdentity",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيد_يدينتيتي_اوث_بروبيرتيس": "azure.mgmt.storage.types.ManagedIdentityAuthProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيد_يدينتيتي_اوث_بروبيرتيس_حدّث": "azure.mgmt.storage.types.ManagedIdentityAuthPropertiesUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيمينت_بوليسي": "azure.mgmt.storage.types.ManagementPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيمينت_بوليسي_أساس_بلوب": "azure.mgmt.storage.types.ManagementPolicyBaseBlob",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيمينت_بوليسي_اكتيون": "azure.mgmt.storage.types.ManagementPolicyAction",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيمينت_بوليسي_بروبيرتيس": "azure.mgmt.storage.types.ManagementPolicyProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيمينت_بوليسي_ديفينيتيون": "azure.mgmt.storage.types.ManagementPolicyDefinition",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيمينت_بوليسي_رول": "azure.mgmt.storage.types.ManagementPolicyRule",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيمينت_بوليسي_ستشيما": "azure.mgmt.storage.types.ManagementPolicySchema",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيمينت_بوليسي_سناب_شوت": "azure.mgmt.storage.types.ManagementPolicySnapShot",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيمينت_بوليسي_صفّي": "azure.mgmt.storage.types.ManagementPolicyFilter",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ماناجيمينت_بوليسي_فيرسيون": "azure.mgmt.storage.types.ManagementPolicyVersion",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_مفتاح_بوليسي": "azure.mgmt.storage.types.KeyPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_مفتاح_فاولت_بروبيرتيس": "azure.mgmt.storage.types.KeyVaultProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_مفتاح_ينكريبتيون_مفتاح_يدينتيتي": "azure.mgmt.storage.types.KeyEncryptionKeyIdentity",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ملف_سيرفيك_بروبيرتيس": "azure.mgmt.storage.types.FileServiceProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ملف_سيرفيك_بروبيرتيس_بروبيرتيس": "azure.mgmt.storage.types.FileServicePropertiesProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ملف_شار": "azure.mgmt.storage.types.FileShare",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ملف_شار_بروبيرتيس": "azure.mgmt.storage.types.FileShareProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ملف_شار_بروبيرتيس_ملف_شار_بيد_بورستينج": "azure.mgmt.storage.types.FileSharePropertiesFileSharePaidBursting",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_مولتيتشانيل": "azure.mgmt.storage.types.Multichannel",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_نفس_سيتينج": "azure.mgmt.storage.types.NfsSetting",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_نيتورك_رول_ضبط": "azure.mgmt.storage.types.NetworkRuleSet",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_وبجيكت_ريبليكاتيون_بوليسي": "azure.mgmt.storage.types.ObjectReplicationPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_وبجيكت_ريبليكاتيون_بوليسي_بروبيرتيس": "azure.mgmt.storage.types.ObjectReplicationPolicyProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_وبجيكت_ريبليكاتيون_بوليسي_بروبيرتيس_بريوريتي_ريبليكاتيون": "azure.mgmt.storage.types.ObjectReplicationPolicyPropertiesPriorityReplication",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_وبجيكت_ريبليكاتيون_بوليسي_بروبيرتيس_تاجس_ريبليكاتيون": "azure.mgmt.storage.types.ObjectReplicationPolicyPropertiesTagsReplication",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_وبجيكت_ريبليكاتيون_بوليسي_بروبيرتيس_ميتريكس": "azure.mgmt.storage.types.ObjectReplicationPolicyPropertiesMetrics",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_وبجيكت_ريبليكاتيون_بوليسي_رول": "azure.mgmt.storage.types.ObjectReplicationPolicyRule",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_وبجيكت_ريبليكاتيون_بوليسي_صفّي": "azure.mgmt.storage.types.ObjectReplicationPolicyFilter",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_وسير_اسيجنيد_يدينتيتي": "azure.mgmt.storage.types.UserAssignedIdentity",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_يدينتيتي": "azure.mgmt.storage.types.Identity",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_يكستينديد_لوكاتيون": "azure.mgmt.storage.types.ExtendedLocation",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_يكسيكوتيون_تارجيت": "azure.mgmt.storage.types.ExecutionTarget",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_يكسيكوتيون_تريجير": "azure.mgmt.storage.types.ExecutionTrigger",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_يكسيكوتيون_تريجير_حدّث": "azure.mgmt.storage.types.ExecutionTriggerUpdate",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_يموتابل_ستوراج_اكاونت": "azure.mgmt.storage.types.ImmutableStorageAccount",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_يموتابل_ستوراج_ويث_فيرسيونينج": "azure.mgmt.storage.types.ImmutableStorageWithVersioning",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_يموتابيليتي_بوليسي": "azure.mgmt.storage.types.ImmutabilityPolicy",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_يموتابيليتي_بوليسي_بروبيرتي": "azure.mgmt.storage.types.ImmutabilityPolicyProperty",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_يموتابيليتي_بوليسي_بروبيرتيس": "azure.mgmt.storage.types.ImmutabilityPolicyProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ينكريبتيون": "azure.mgmt.storage.types.Encryption",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ينكريبتيون_سكوب": "azure.mgmt.storage.types.EncryptionScope",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ينكريبتيون_سكوب_بروبيرتيس": "azure.mgmt.storage.types.EncryptionScopeProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ينكريبتيون_سكوب_مفتاح_فاولت_بروبيرتيس": "azure.mgmt.storage.types.EncryptionScopeKeyVaultProperties",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ينكريبتيون_سيرفيسيس": "azure.mgmt.storage.types.EncryptionServices",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ينكريبتيون_سيرفيك": "azure.mgmt.storage.types.EncryptionService",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ينكريبتيون_يدينتيتي": "azure.mgmt.storage.types.EncryptionIdentity",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_ينكريبتيون_ين_ترانسيت": "azure.mgmt.storage.types.EncryptionInTransit",
}

AZURE_MGMT_STORAGE_CONSTS = {
    "أزور_إدارة_تخزين_مجمت_ستوراج_TYPE_تشيكينج": "azure.mgmt.storage.TYPE_CHECKING",
    "أزور_إدارة_تخزين_مجمت_ستوراج_أنواع_TYPE_تشيكينج": "azure.mgmt.storage.types.TYPE_CHECKING",
    "أزور_إدارة_تخزين_مجمت_ستوراج_فيرسيون": "azure.mgmt.storage.VERSION",
    "أزور_إدارة_تخزين_مجمت_ستوراج_موديلس_TYPE_تشيكينج": "azure.mgmt.storage.models.TYPE_CHECKING",
    "أزور_إدارة_تخزين_مجمت_ستوراج_وبيراتيونس_TYPE_تشيكينج": "azure.mgmt.storage.operations.TYPE_CHECKING",
    "أزور_إدارة_تخزين_مجمت_ستوراج_يو_TYPE_تشيكينج": "azure.mgmt.storage.aio.TYPE_CHECKING",
    "أزور_إدارة_تخزين_مجمت_ستوراج_يو_وبيراتيونس_TYPE_تشيكينج": "azure.mgmt.storage.aio.operations.TYPE_CHECKING",
}

IMPORT_MODULES = ['azure.mgmt.storage', 'azure.mgmt.storage.aio', 'azure.mgmt.storage.aio.operations', 'azure.mgmt.storage.models', 'azure.mgmt.storage.operations', 'azure.mgmt.storage.types']
IMPORT_CHECK = r"(?<![\w.])(?:azure.mgmt.storage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AZURE_MGMT_STORAGE_HELP = [
    "# azure_mgmt_storage - إدارة التخزين في أزور",
]

_AZURE_MGMT_STORAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _azure_mgmt_storage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AZURE_MGMT_STORAGE_CONSTS:
        return AZURE_MGMT_STORAGE_CONSTS[word]
    if word in AZURE_MGMT_STORAGE_FUNCS:
        return AZURE_MGMT_STORAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AZURE_MGMT_STORAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AZURE_MGMT_STORAGE_TOKEN.sub(_azure_mgmt_storage_replace, text)
