import pickle
import pandas as pd
from herb_ingre_tar import *
from construct_network import *
from herb_distance_generation import *
from herb_herb_pairs import *
import disease


#def main():
# make the store_edge_type = true, data_to_float =true,
g_obj = Construct_Network("source_data/toy.sif")
#g_obj = Construct_Network("source_data/net_sif_liver.sif")
# ingredients_obj = Ingredients('source_data/stitch_com_entry_ids.csv', 0)
#filename = 'source_data/wbNBI/chemical_predict_target_screen.xlsx'
#ingredients_obj = Ingredients(filename, 0, 'hum')
filename = 'source_data/stitch/new_database_chemical_target_sum.xlsx'

ingredients_obj = Ingredients(filename, 700, 'hum') 
ingredients_obj.ingredients_target_dict(g_obj.G.nodes)

# herb_obj = Herb('source_data/herb_ingredient_pairs.csv')
filename_2 = 'source_data/all ingredient intergration/herb_ingre_id_23_0909_2.csv'
herb_obj = Herb(filename_2)
herb_obj.herb_ingre_dic(ingredients_obj.ingre_tar_dict)
herb_obj.herb_ingretargets_dic(ingredients_obj.ingre_tar_dict)
h2 = herb_obj.herb_ingre_dic(ingredients_obj.ingre_tar_dict)

#herb_info = Herb_Info('source_data/herb_info.txt')
filename_3 = 'source_data/all ingredient intergration/herb_id_23_0909_v2.csv'
herb_info = Herb_Info(filename_3)

fangji = FangJi('source_data/prescription.txt', herb_info.herb_pinyin_dic)

#disease_file_name = 'source_data/CTD_D008103_genes_20200306081710.csv'
disease_file_name = 'source_data/jiaqi_disease_genes_moxing_20231220.csv'
#disease_file_name = 'source_data/jiaqi_CVA_D008103_genes.csv'
disease_obj = disease.Disease(disease_file_name, g_obj)

herb_distance_obj = Herb_Distance(g_obj, ingredients_obj, herb_obj, disease_obj, herb_info)

result_dict = {'g_obj': g_obj,
                'ingredients_obj': ingredients_obj,
                'herb_obj': herb_obj,
                'herb_distance_obj': herb_distance_obj,
                'fangji': fangji,
               'herb_info': herb_info,
               'diseease_obj':disease_obj}


    # with(open('source_data/TCM_result_dict.obj', 'wb')) as handle:
    #     pickle.dump(result_dict, handle)

# main()
# #result_dict = pickle.load(open('C://Users//yinyin//Desktop//Project//tcm_tissue_net/source_data/TCM_result_dict.obj', 'rb'))
# g_obj = result_dict['g_obj']
# ingredients_obj = result_dict['ingredients_obj']
# herb_obj = result_dict['herb_obj']
# herb_distance_obj = result_dict['herb_distance_obj']
# fangji = result_dict['fangji']
# herb_info = result_dict['herb_info']