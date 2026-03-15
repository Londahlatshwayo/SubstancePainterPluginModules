characterAssetDetailList = ["T", "CHR"]
heroPropsAssetDetailList = ["T", "HPRP"]
propsAssetDetailList = ["T", "PRP"]
NPCAssetDetailList = ["T", "MISC"]

def ValidateNameCharacters(AssetType_acronym, AssetTypeDetail01):
    IsValidationPassed = None
    if AssetType_acronym != "T":
        IsValidationPassed = False
    elif AssetTypeDetail01 not in characterAssetDetailList:
        IsValidationPassed = False
    else: 
        IsValidationPassed = True
    return IsValidationPassed

def ValidateNameHeroProps(AssetType_acronym, AssetTypeDetail01):
    IsValidationPassed = None
    if AssetType_acronym != "T":
        IsValidationPassed = False
    elif AssetTypeDetail01 not in heroPropsAssetDetailList:
        IsValidationPassed = False
    else: 
        IsValidationPassed = True
    return IsValidationPassed

def ValidateNameProps(AssetType_acronym, AssetTypeDetail01):
    IsValidationPassed = None
    if AssetType_acronym != "T":
        IsValidationPassed = False
    elif AssetTypeDetail01 not in propsAssetDetailList:
        IsValidationPassed = False
    else: 
        IsValidationPassed = True
    return IsValidationPassed

def ValidateNameNPCs(AssetType_acronym, AssetTypeDetail01):
    IsValidationPassed = None
    if AssetType_acronym != "T":
        IsValidationPassed = False
    elif AssetTypeDetail01 not in NPCAssetDetailList:
        IsValidationPassed = False
    else: 
        IsValidationPassed = True
    return IsValidationPassed


def ValidateName(AssetType, TextureSetName: str):
    TextureSetName_Acronyms = TextureSetName.split("_")

    #Template validation
    if len(TextureSetName_Acronyms) != 4:
        return False
    
    AssetType_Acronym, AssetTypeDetail01, AssetID = TextureSetName_Acronyms

    # Asset ID validation
    if ((AssetID) != 2) or (not AssetID.isdigit()):
        return False
    
    if AssetType == "Characters":
       return ValidateNameCharacters(AssetType_Acronym, AssetTypeDetail01)
       
    elif AssetType == "Hero Props":
        return ValidateNameHeroProps(AssetType_Acronym, AssetTypeDetail01)
    
    elif AssetType == "Props":
        return ValidateNameHeroProps(AssetType_Acronym, AssetTypeDetail01)
    
    elif AssetType == "NPCs":
        return ValidateNameHeroProps(AssetType_Acronym, AssetTypeDetail01)
    
    return False
    
    