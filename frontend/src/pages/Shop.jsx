import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { ShoppingCart, Coins, Check, Lock, Sparkles, ArrowLeft } from 'lucide-react';
import { toast } from 'sonner';
import { API } from '../App';
import StudentSidebar from '../components/StudentSidebar';
import '../styles/quiz-animations.css';

export default function Shop() {
  const navigate = useNavigate();
  const userId = localStorage.getItem('userId');
  
  const [shopItems, setShopItems] = useState([]);
  const [userCoins, setUserCoins] = useState(0);
  const [inventory, setInventory] = useState({ owned_items: [], equipped_avatar: null, equipped_theme: null });
  const [selectedCategory, setSelectedCategory] = useState('all');
  const [loading, setLoading] = useState(true);
  const [purchasing, setPurchasing] = useState(null);

  useEffect(() => {
    loadShopData();
  }, []);

  const loadShopData = async () => {
    try {
      // Load shop items
      const itemsRes = await fetch(`${API}/coins-shop/shop/items`);
      if (itemsRes.ok) {
        const items = await itemsRes.json();
        setShopItems(items);
      }

      // Load user coins
      const coinsRes = await fetch(`${API}/coins-shop/coins/${userId}`);
      if (coinsRes.ok) {
        const data = await coinsRes.json();
        setUserCoins(data.coins || 0);
      }

      // Load user inventory
      const invRes = await fetch(`${API}/coins-shop/inventory/${userId}`);
      if (invRes.ok) {
        const inv = await invRes.json();
        setInventory(inv);
      }

      setLoading(false);
    } catch (error) {
      console.error('Error loading shop:', error);
      toast.error('Gabim në ngarkimin e shop');
      setLoading(false);
    }
  };

  const handlePurchase = async (item) => {
    if (inventory.owned_items?.includes(item.item_id)) {
      toast.info('Tashmë e keni këtë!');
      return;
    }

    if (userCoins < item.price) {
      toast.error('Nuk keni mjaftueshëm monedha!');
      return;
    }

    setPurchasing(item.item_id);

    try {
      const res = await fetch(`${API}/coins-shop/shop/purchase?user_id=${userId}&item_id=${item.item_id}`, {
        method: 'POST'
      });

      if (res.ok) {
        const data = await res.json();
        toast.success(`🎉 Bletë ${item.name_sq}!`);
        setUserCoins(data.coins_remaining);
        
        // Reload inventory
        const invRes = await fetch(`${API}/coins-shop/inventory/${userId}`);
        if (invRes.ok) {
          const inv = await invRes.json();
          setInventory(inv);
        }
      } else {
        const error = await res.json();
        toast.error(error.detail || 'Gabim në blerje');
      }
    } catch (error) {
      console.error('Purchase error:', error);
      toast.error('Gabim në blerje');
    } finally {
      setPurchasing(null);
    }
  };

  const handleEquip = async (item) => {
    try {
      const res = await fetch(`${API}/coins-shop/inventory/equip?user_id=${userId}&item_id=${item.item_id}`, {
        method: 'POST'
      });

      if (res.ok) {
        toast.success(`✅ ${item.name_sq} u aktivizua!`);
        
        // Update inventory
        if (item.category === 'avatar') {
          setInventory(prev => ({ ...prev, equipped_avatar: item.item_id }));
        } else if (item.category === 'theme') {
          setInventory(prev => ({ ...prev, equipped_theme: item.item_id }));
        }
      }
    } catch (error) {
      console.error('Equip error:', error);
      toast.error('Gabim në aktivizim');
    }
  };

  const categories = [
    { id: 'all', name: 'Të Gjitha', icon: '🛍️' },
    { id: 'avatar', name: 'Avatare', icon: '😊' },
    { id: 'theme', name: 'Tema', icon: '🎨' },
    { id: 'effect', name: 'Efekte', icon: '✨' }
  ];

  const filteredItems = selectedCategory === 'all' 
    ? shopItems 
    : shopItems.filter(item => item.category === selectedCategory);

  const isOwned = (itemId) => inventory.owned_items?.includes(itemId);
  const isEquipped = (itemId, category) => {
    if (category === 'avatar') return inventory.equipped_avatar === itemId;
    if (category === 'theme') return inventory.equipped_theme === itemId;
    return false;
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50 flex items-center justify-center">
        <div className="text-2xl">Duke ngarkuar shop-in...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-100 via-pink-100 to-blue-100">
      <StudentSidebar />
      
      <div className="flex-1 lg:ml-64 transition-all duration-300">
        {/* Header */}
        <div className="bg-white shadow-md sticky top-0 z-10">
          <div className="max-w-7xl mx-auto px-4 py-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-4">
                <Button variant="outline" onClick={() => navigate(-1)}>
                  <ArrowLeft className="w-5 h-5" />
                </Button>
                <div>
                  <h1 className="text-3xl font-bold text-gray-900 flex items-center gap-2">
                    <ShoppingCart className="w-8 h-8 text-purple-600" />
                    Shop
                  </h1>
                  <p className="text-gray-600">Bli avatare, tema dhe efekte!</p>
                </div>
              </div>

              {/* Coins Display */}
              <div className="bg-gradient-to-r from-yellow-400 to-amber-500 text-white px-8 py-3 rounded-2xl shadow-xl flex items-center gap-3 animate-pulse-glow">
                <Coins className="w-8 h-8" />
                <div>
                  <div className="text-3xl font-bold">{userCoins}</div>
                  <div className="text-sm opacity-90">Monedhat e tua</div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div className="max-w-7xl mx-auto px-4 py-6">
          {/* Category Filter */}
          <div className="mb-6 flex gap-3 flex-wrap">
            {categories.map(cat => (
              <Button
                key={cat.id}
                onClick={() => setSelectedCategory(cat.id)}
                variant={selectedCategory === cat.id ? 'default' : 'outline'}
                className={`${selectedCategory === cat.id ? 'bg-gradient-to-r from-purple-500 to-pink-500 text-white' : ''}`}
              >
                <span className="text-xl mr-2">{cat.icon}</span>
                {cat.name}
              </Button>
            ))}
          </div>

          {/* Shop Items Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {filteredItems.map(item => {
              const owned = isOwned(item.item_id);
              const equipped = isEquipped(item.item_id, item.category);
              const canAfford = userCoins >= item.price;

              return (
                <Card 
                  key={item.item_id} 
                  className={`relative overflow-hidden transition-all hover:scale-105 ${
                    equipped ? 'ring-4 ring-green-400' : ''
                  } ${owned ? 'bg-gradient-to-br from-green-50 to-emerald-50' : ''}`}
                >
                  <CardHeader className="text-center pb-3">
                    {/* Item Icon */}
                    <div className="text-7xl mb-3 animate-float">{item.icon}</div>
                    
                    {/* Equipped badge */}
                    {equipped && (
                      <div className="absolute top-2 right-2 bg-green-500 text-white px-3 py-1 rounded-full text-xs font-bold flex items-center gap-1">
                        <Check className="w-3 h-3" />
                        Aktiv
                      </div>
                    )}

                    {/* Owned badge */}
                    {owned && !equipped && (
                      <div className="absolute top-2 right-2 bg-blue-500 text-white px-3 py-1 rounded-full text-xs font-bold flex items-center gap-1">
                        <Check className="w-3 h-3" />
                        Zotëruar
                      </div>
                    )}

                    <CardTitle className="text-xl">{item.name_sq}</CardTitle>
                    <p className="text-sm text-gray-600">{item.description_sq}</p>
                  </CardHeader>

                  <CardContent className="text-center">
                    {/* Price */}
                    <div className="mb-4 flex items-center justify-center gap-2">
                      <Coins className="w-6 h-6 text-yellow-600" />
                      <span className="text-3xl font-bold text-yellow-600">{item.price}</span>
                    </div>

                    {/* Action Buttons */}
                    {owned ? (
                      equipped ? (
                        <Button disabled className="w-full bg-green-500">
                          <Check className="w-5 h-5 mr-2" />
                          Në Përdorim
                        </Button>
                      ) : item.category === 'avatar' || item.category === 'theme' ? (
                        <Button 
                          onClick={() => handleEquip(item)}
                          className="w-full bg-blue-500 hover:bg-blue-600"
                        >
                          <Sparkles className="w-5 h-5 mr-2" />
                          Aktivizo
                        </Button>
                      ) : (
                        <Button disabled className="w-full bg-gray-400">
                          <Check className="w-5 h-5 mr-2" />
                          Zotëruar
                        </Button>
                      )
                    ) : (
                      <Button
                        onClick={() => handlePurchase(item)}
                        disabled={!canAfford || purchasing === item.item_id}
                        className={`w-full ${
                          canAfford 
                            ? 'bg-gradient-to-r from-purple-500 to-pink-500 hover:from-purple-600 hover:to-pink-600' 
                            : 'bg-gray-400'
                        }`}
                      >
                        {purchasing === item.item_id ? (
                          <span>Duke blerë...</span>
                        ) : canAfford ? (
                          <>
                            <ShoppingCart className="w-5 h-5 mr-2" />
                            Bli Tani
                          </>
                        ) : (
                          <>
                            <Lock className="w-5 h-5 mr-2" />
                            Nuk ke mjaftueshëm
                          </>
                        )}
                      </Button>
                    )}
                  </CardContent>
                </Card>
              );
            })}
          </div>

          {/* Empty state */}
          {filteredItems.length === 0 && (
            <div className="text-center py-12">
              <div className="text-6xl mb-4">🛍️</div>
              <h3 className="text-2xl font-bold text-gray-700 mb-2">Asnjë artikull</h3>
              <p className="text-gray-600">Nuk ka artikuj në këtë kategori.</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
