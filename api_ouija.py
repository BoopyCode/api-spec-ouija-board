#!/usr/bin/env python3
# API Spec Ouija Board - When docs lie, let spirits guide your requests
# Warning: Results may be haunted by legacy endpoints

import sys
import json
import random
from urllib import request, parse

class APIOuija:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')
        self.spirits = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']
        self.ghost_params = ['id', 'page', 'limit', 'sort', 'filter']
        
    def consult_board(self, endpoint):
        """Ask the spirits what this endpoint might accept"""
        method = random.choice(self.spirits)
        
        # Ghosts love nesting things randomly
        if random.random() > 0.7:
            endpoint += f'/{random.randint(1, 100)}'
        
        url = f'{self.base_url}/{endpoint.lstrip("/")}'
        
        # Sometimes spirits add query params
        params = {}
        if random.random() > 0.5:
            param = random.choice(self.ghost_params)
            params[param] = random.choice(['1', 'true', 'asc', '10'])
        
        if params:
            url += '?' + parse.urlencode(params)
        
        return {
            'method': method,
            'url': url,
            'confidence': random.randint(1, 100),  # Spirit confidence level
            'message': random.choice([
                'The spirits say try this... maybe',
                'Ghosts in the machine suggest:',
                'Ectoplasmic residue indicates:',
                'A friendly poltergeist whispers:'
            ])
        }
    
    def seance(self, endpoint, attempts=3):
        """Attempt to communicate with the API underworld"""
        print(f'\n🔮 Conducting seance for: {endpoint}')
        print('-' * 40)
        
        for i in range(attempts):
            suggestion = self.consult_board(endpoint)
            print(f'\nAttempt {i+1}: {suggestion["message"]}')
            print(f'Method: {suggestion["method"]}')
            print(f'URL: {suggestion["url"]}')
            print(f'Spirit Confidence: {suggestion["confidence"]}%')
            
            if suggestion['confidence'] > 75:
                print('💫 Strong spiritual alignment detected!')
            elif suggestion['confidence'] < 25:
                print('👻 Weak signal - the API ghosts are shy today')
            
            if i < attempts - 1:
                input('\nPress Enter to ask spirits again...')
        
        print('\n✨ Seance complete. Good luck, mortal! ✨')

def main():
    if len(sys.argv) < 3:
        print('Usage: python api_ouija.py <base_url> <endpoint>')
        print('Example: python api_ouija.py https://api.example.com /users')
        sys.exit(1)
    
    base_url = sys.argv[1]
    endpoint = sys.argv[2]
    
    board = APIOuija(base_url)
    board.seance(endpoint)

if __name__ == '__main__':
    main()