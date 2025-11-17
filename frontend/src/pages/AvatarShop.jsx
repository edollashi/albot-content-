import { useState, useEffect } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { Card, CardContent, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { ArrowLeft, ShoppingCart, Sparkles, Crown, Star } from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

const RARITY_COLORS = {
  common: "bg-gray-100 border-gray-300 text-gray-700",
  rare: "bg-blue-100 border-blue-400 text-blue-700",
  epic: "bg-purple-100 border-purple-400 text-purple-700",
  legendary: "bg-yellow-100 border-yellow-400 text-yellow-700"
};

const RARITY_ICONS = {
  common: "⚪",
  rare: "🔵",
  epic: "🟣",
  legendary: "🌟"
};

export default function AvatarShop() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const userId = searchParams.get('userId');
  
  const [avatar, setAvatar] = useState(null);
  const [shopItems, setShopItems] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState('all');
  const [loading, setLoading] = useState(true);
  const [purchasing, setPurchasing] = useState(false);

  useEffect(() => {
    if (userId) {
      loadData();
    }
  }, [userId]);

  const loadData = async () => {
    try {
      // Load user avatar
      const avatarRes = await fetch(`${BACKEND_URL}/api/school/avatar/${userId}`);
      if (avatarRes.ok) {
        const avatarData = await avatarRes.json();
        setAvatar(avatarData);
      }

      // Load shop items
      const shopRes = await fetch(`${BACKEND_URL}/api/school/shop/items`);
      if (shopRes.ok) {
        const items = await shopRes.json();
        setShopItems(items);
      }
    } catch (error) {
      console.error("Error loading data:", error);
      toast.error("Gabim në ngarkimin e dyqanit");
    }
    setLoading(false);
  };

  const handlePurchase = async (item) => {
    if (!avatar) return;
    
    if (avatar.owned_items.includes(item.id)) {
      toast.info("E ke blerë tashmë këtë artikull!");
      return;
    }

    if (avatar.available_coins < item.cost) {
      toast.error(`Nuk ke mjaft monedha! Të nevojiten ${item.cost - avatar.available_coins} monedha të tjera.`);
      return;
    }

    setPurchasing(true);
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/avatar/purchase`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          user_id: userId,
          item_id: item.id
        })
      });

      if (response.ok) {
        const result = await response.json();
        toast.success(`🎉 Bleve ${item.name_sq}! Të mbetën ${result.remaining_coins} monedha.`);
        
        // Reload data
        await loadData();
      } else {
        toast.error("Gabim në blerje");
      }
    } catch (error) {
      console.error("Purchase error:", error);
      toast.error("Gabim në blerje");
    }
    setPurchasing(false);
  };

  const handleEquip = async (item) => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/avatar/equip`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          user_id: userId,
          item_id: item.id,
          category: item.category
        })
      });

      if (response.ok) {
        toast.success(`✅ Vishur: ${item.name_sq}`);
        await loadData();
      }
    } catch (error) {
      console.error("Equip error:", error);
    }
  };

  const categories = [
    { id: 'all', name: 'Të Gjitha', emoji: '🛍️' },
    { id: 'body', name: 'Trupi', emoji: '👤' },
    { id: 'face', name: 'Fytyra', emoji: '😊' },
    { id: 'hair', name: 'Flokët', emoji: '💇' },
    { id: 'accessory', name: 'Aksesorë', emoji: '👑' },
    { id: 'background', name: 'Sfondi', emoji: '🌈' }
  ];

  const filteredItems = selectedCategory === 'all' 
    ? shopItems 
    : shopItems.filter(item => item.category === selectedCategory);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-pink-100 via-purple-100 to-blue-100">
      {/* Header */}
      <div className="bg-white/80 backdrop-blur-sm border-b sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <Button
              variant="ghost"
              onClick={() => navigate(`/dashboard/${userId}`)}
            >
              <ArrowLeft className="w-5 h-5 mr-2" />
              Kthehu
            </Button>
            
            <div className="flex items-center gap-6">
              <div className="bg-gradient-to-r from-yellow-400 to-orange-400 px-6 py-3 rounded-full shadow-lg">
                <span className="text-2xl font-black text-white">
                  🪙 {avatar?.available_coins || 0} Monedha
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        {/* Title */}
        <div className="text-center mb-8">
          <div className="text-6xl mb-4">🛍️</div>
          <h1 className="text-5xl font-black mb-2" style={{fontFamily: 'Fredoka'}}>
            <span className="bg-gradient-to-r from-pink-600 to-purple-600 bg-clip-text text-transparent">
              Dyqani i Avatarëve
            </span>
          </h1>
          <p className="text-xl text-gray-600">
            Personalizo personazhin tënd me rroba dhe aksesorë!
          </p>
        </div>

        {/* Category Tabs */}
        <div className="flex flex-wrap gap-3 justify-center mb-8">
          {categories.map(cat => (
            <Button
              key={cat.id}
              onClick={() => setSelectedCategory(cat.id)}
              className={`px-6 py-3 text-lg font-bold ${
                selectedCategory === cat.id
                  ? 'bg-gradient-to-r from-purple-600 to-pink-600 text-white'
                  : 'bg-white text-gray-700 hover:bg-gray-100'
              }`}
            >
              {cat.emoji} {cat.name}
            </Button>
          ))}
        </div>

        {/* Items Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {filteredItems.map(item => {
            const isOwned = avatar?.owned_items.includes(item.id);
            const isEquipped = Object.values(avatar?.equipped_items || {}).includes(item.id);
            
            return (
              <Card 
                key={item.id} 
                className={`relative overflow-hidden hover:shadow-2xl transition border-4 ${
                  isEquipped ? 'border-green-400 bg-green-50' : RARITY_COLORS[item.rarity]
                }`}
              >
                <CardHeader>
                  {/* Rarity Badge */}
                  <div className="absolute top-2 right-2">
                    <span className="text-2xl">{RARITY_ICONS[item.rarity]}</span>
                  </div>
                  
                  {/* Item Emoji/Icon */}
                  <div className="text-7xl text-center mb-3">
                    {item.emoji}
                  </div>
                  
                  <CardTitle className="text-center text-lg">
                    {item.name_sq}
                  </CardTitle>
                </CardHeader>
                
                <CardContent>
                  <p className="text-sm text-gray-600 text-center mb-4">
                    {item.description_sq}
                  </p>
                  
                  {isEquipped ? (
                    <div className="text-center">
                      <div className="bg-green-500 text-white py-3 px-4 rounded-lg font-bold">
                        ✓ E Vishur
                      </div>
                    </div>
                  ) : isOwned ? (
                    <Button
                      onClick={() => handleEquip(item)}
                      className="w-full bg-blue-500 hover:bg-blue-600"
                    >
                      <Sparkles className="w-4 h-4 mr-2" />
                      Vishe
                    </Button>
                  ) : (
                    <Button
                      onClick={() => handlePurchase(item)}
                      disabled={purchasing || (avatar?.available_coins < item.cost)}
                      className="w-full bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 disabled:opacity-50"
                    >
                      <ShoppingCart className="w-4 h-4 mr-2" />
                      {item.cost === 0 ? 'Falas!' : `${item.cost} 🪙`}
                    </Button>
                  )}
                </CardContent>
              </Card>
            );
          })}
        </div>

        {filteredItems.length === 0 && (
          <div className="text-center py-20">
            <p className="text-2xl text-gray-500">Nuk ka artikuj në këtë kategori</p>
          </div>
        )}
      </div>
    </div>
  );
}
