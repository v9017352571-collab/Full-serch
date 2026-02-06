import sys
from Архив.mapapi_Arc import show_map
from Архив.geocoder import get_ll_span


def main():
    x = ' '.join(sys.argv[1:])
    if x:
        ll_spn = get_ll_span(x)
        ll = ll_spn[0]
        spn = ll_spn[1]
        show_map(f'll={ll}&spn={spn}', f'pt={ll}')
    else:
        print('Давай по новай Миша, все фигня.')



if __name__ == '__main__':
    main()