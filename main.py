from datetime import datetime
from handle_missing_data import fill_coordinates_for_schools_missing_it, print_info_about_schools_missing_coordinates, make_missing_schools_csv
from filter_schools import make_filtered_schools_csvs
from make_map import make_map
from get_all_schools_data import get_all_school_org_numbers, get_chosen_info_for_each_school
from get_all_sub_unities_of_private_schools import get_all_sub_unities_of_private_schools
from add_info_for_schools_receiving_state_funding import add_column_with_state_funding_info, double_check_private_schools_without_funding_manually
import pandas as pd



def main():
    def hent_data_og_fyll_manglende_koordinater():
        # Hent alle organisasjonsnummerene til skoler fra nasjonalt skoleregister
        all_org_numbers_df = get_all_school_org_numbers()
        # Hent all informasjon vi ønsker per skole i en samlet df
        all_schools_df = get_chosen_info_for_each_school(all_org_numbers_df)

        #all_schools_df = pd.read_csv("alle_skoler_test.csv", comment="#", dtype={"Organisasjonsnummer": str})
        
        # Fyll alle_skoler_df-en med koordinater vi vet mangler
        return fill_coordinates_for_schools_missing_it("skoler_som_mangler_koordinater_under_oppdatering.csv", all_schools_df)

    def kryssjekk_private_skoler_med_liste_fra_Udir(all_schools_df):
        # Legg til ny kolonne "GodkjentEtterLovenIfølgeUdir"
        nyeste_liste_fra_Udir = "private_skoler_godkjent_etter_loven_fra_Udir_110122026.csv"
        #sub_unities_df = get_all_sub_unities_of_private_schools(nyeste_liste_fra_Udir)
        nyeste_underliste = pd.read_csv("underenheter_private_skoler_godkjent_etter_loven_fra_Udir_110122026.csv", comment="#", dtype={"Orgnummer": str})
        all_schools_df = add_column_with_state_funding_info(nyeste_liste_fra_Udir, nyeste_underliste, all_schools_df)
        return all_schools_df

    def lag_filtrerte_csver_og_kart(all_schools_df: pd. DataFrame, filtrerte_csver_dato: str = datetime.now().strftime("%d%m%Y_%H%M"), kart_navn: str = "index.html"):
        # Lag alle ønskede grupperinger i csv-filer
        make_filtered_schools_csvs(all_schools_df)
        # Lag kart basert på de filtrerte csv-filene med gitt datostempling
        make_map(filtrerte_csver_dato, kart_navn)

    #df = hent_data_og_fyll_manglende_koordinater()
    #df = pd.read_csv("alle_skoler_med_fylte_koordinater_11122026_0829.csv", comment="#", dtype={"Organisasjonsnummer": str})
    #df = kryssjekk_private_skoler_med_liste_fra_Udir(df)
    #df = double_check_private_schools_without_funding_manually("alle_skoler_med_privatskolelovkolonne11122026_1000.csv")
    df = pd.read_csv("alle_skoler_med_privatskolelovkolonne11122026_1000.csv", comment="#", dtype={"Organisasjonsnummer": str})
    lag_filtrerte_csver_og_kart(df)
    

main()