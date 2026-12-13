from struct import pack as pk
from typing import List
from dataclasses import dataclass

from .utils import SCHOOLS, SPELL_TYPES

@dataclass
class BaseSchoolStats:
    school: int
    level: int
    archmastery: int
    hp: int
    mana: int
    pipchance: int
    uni_pserve: int
    fire_pserve: int
    ice_pserve: int
    storm_pserve: int
    myth_pserve: int
    life_pserve: int
    death_pserve: int
    balance_pserve: int
    shad_rating: int

class MagicXPConfig:
    def __init__(self, obj: dict):
        classinfo_list = obj["m_classInfo"]
        levelinfo_list = obj["m_levelInfo"]
        self.class_stats = []
        levelinfo_dict = {}
        
        for levelinfo in levelinfo_list:
            levelinfo_dict[levelinfo["m_level"]] = levelinfo

        for i, classinfo in enumerate(classinfo_list):
            classname = classinfo["m_className"]
            classlevelinfo_list = classinfo["m_classLevelInfo"]
            
            if i < 7: # Main Schools
                for classlevelinfo in classlevelinfo_list:
                    school = SCHOOLS.index(classname)
                    level = classlevelinfo["m_level"]
                    levelinfo = levelinfo_dict[level]
                    
                    def decide_class_and_level(key: str):
                        info = classlevelinfo[key]
                        if info == 0.0: return levelinfo[key]
                        return info
                    
                    archmastery = decide_class_and_level("m_archmastery")
                    hp = decide_class_and_level("m_hitpoints")
                    mana = decide_class_and_level("m_mana")
                    pipchance = round(decide_class_and_level("m_pipChance")*100)
                    uni_pserve = decide_class_and_level("m_pipConversionRatingAllSchools")
                    fire_pserve = decide_class_and_level("m_pipConversionRatingFire")
                    ice_pserve = decide_class_and_level("m_pipConversionRatingIce")
                    storm_pserve = decide_class_and_level("m_pipConversionRatingStorm")
                    myth_pserve = decide_class_and_level("m_pipConversionRatingMyth")
                    life_pserve = decide_class_and_level("m_pipConversionRatingLife")
                    death_pserve = decide_class_and_level("m_pipConversionRatingDeath")
                    balance_pserve = decide_class_and_level("m_pipConversionRatingBalance")
                    shad_rating = decide_class_and_level("m_shadowPipRating")
                    
                    self.class_stats.append(
                        BaseSchoolStats(
                            school, level, archmastery, hp, mana, pipchance, 
                            uni_pserve, fire_pserve, ice_pserve, storm_pserve, myth_pserve, life_pserve, death_pserve, balance_pserve, 
                            shad_rating
                            )
                        )
            
        
   

