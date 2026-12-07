from handle_missing_data import fill_coordinates_for_schools_missing_it, print_info_about_schools_missing_coordinates, make_missing_schools_csv
from filter_schools import update_filtered_schools_csvs
from make_map import make_map



def main():
    alle_skoler_filnavn = "alle_skoler_06122026_1102.csv"
    #fill_coordinates_for_schools_missing_it("skoler_som_mangler_koordinater_under_oppdatering.csv", alle_skoler_filnavn)
    #update_filtered_schools_csvs(alle_skoler_csv_filnavn=alle_skoler_filnavn)
    dato = "07122026_1225"
    make_map(dato)
main()