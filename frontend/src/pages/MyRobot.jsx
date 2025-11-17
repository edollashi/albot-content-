import { useState, useEffect } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { Card, CardContent } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { ArrowLeft, ShoppingCart, Settings, Zap } from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

export default function MyRobot() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const userId = searchParams.get('userId') || 'demo-student-1';
  
  const [avatar, setAvatar] = useState(null);
  const [ownedItems, setOwnedItems] = useState([]);
  const [equippedItems, setEquippedItems] = useState({});
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadRobotData();
  }, [userId]);

  const loadRobotData = async () => {
    try {
      // Load user avatar
      const avatarRes = await fetch(`${BACKEND_URL}/api/school/avatar/${userId}`);
      if (avatarRes.ok) {
        const avatarData = await avatarRes.json();
        setAvatar(avatarData);
        setEquippedItems(avatarData.equipped_items || {});

        // Load owned items details
        if (avatarData.owned_items && avatarData.owned_items.length > 0) {
          const itemsRes = await fetch(`${BACKEND_URL}/api/school/shop/items`);
          if (itemsRes.ok) {
            const allItems = await itemsRes.json();
            const owned = allItems.filter(item => avatarData.owned_items.includes(item.id));
            setOwnedItems(owned);
          }
        }
      }
    } catch (error) {
      console.error("Error loading robot:", error);
      toast.error("Gabim në ngarkimin e robotit");
    }
    setLoading(false);
  };

  const handleEquipItem = async (item) => {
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
        toast.success(`✅ ${item.name_sq} u vendos në robot!`);
        await loadRobotData(); // Reload to see changes
      } else {
        toast.error("Gabim në vendosjen e pjesës");
      }
    } catch (error) {
      console.error("Equip error:", error);
      toast.error("Gabim në vendosjen e pjesës");
    }
  };

  const getEquippedItem = (category) => {
    const itemId = equippedItems[category];
    return ownedItems.find(item => item.id === itemId);
  };

  const getRobotImage = () => {
    // Get equipped robot parts
    const head = getEquippedItem('robot_head');
    const body = getEquippedItem('robot_body');
    
    // If no parts equipped, show default robot
    if (!head && !body) {
      return "https://api.dicebear.com/7.x/bottts/svg?seed=default-robot&size=300";
    }

    // Build robot from equipped parts
    let robotSeed = "custom-robot";
    let colors = "blue,silver";
    
    if (body) {
      if (body.name_sq.includes("Kaltër")) colors = "blue";
      else if (body.name_sq.includes("Kuq")) colors = "red";
      else if (body.name_sq.includes("Gjelbër")) colors = "green";
      else if (body.name_sq.includes("Ari")) colors = "yellow";
      else if (body.name_sq.includes("Ylberi")) colors = "orange,yellow,green,blue,purple";
    }

    return `https://api.dicebear.com/7.x/bottts/svg?seed=${robotSeed}&size=400&colors=${colors}`;
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50 flex items-center justify-center">
        <div className="text-2xl">Duke ngarkuar...</div>
      </div>
    );
  }

  const robotCategories = ['robot_head', 'robot_body', 'robot_arms', 'robot_legs'];
  const accessoryCategories = ['robot_accessory', 'robot_effect'];

  return (
    <div className="min-h-screen bg-gradient-to-b from-blue-50 via-purple-50 to-pink-50">
      {/* Header */}
      <div className="bg-white shadow-md sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
          <button
            onClick={() => navigate(-1)}
            className="flex items-center text-gray-600 hover:text-gray-900"
          >
            <ArrowLeft className="w-5 h-5 mr-2" />
            Kthehu
          </button>
          
          <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
            🤖 Roboti Im
          </h1>

          <div className="flex items-center gap-4">
            <div className="bg-gradient-to-r from-yellow-400 to-orange-400 text-white px-4 py-2 rounded-full font-bold flex items-center gap-2">
              🪙 {avatar?.available_coins || 0} Monedha
            </div>
            <button
              onClick={() => navigate(`/avatar-shop?userId=${userId}`)}
              className="bg-gradient-to-r from-green-500 to-blue-500 text-white px-4 py-2 rounded-full font-bold flex items-center gap-2 hover:scale-105 transition-transform"
            >
              <ShoppingCart className="w-5 h-5" />
              Dyqani
            </button>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left: Robot Parts */}
          <div className="lg:col-span-1">
            <Card className="bg-white/80 backdrop-blur">
              <CardContent className="p-6">
                <h2 className="text-2xl font-bold mb-4 flex items-center gap-2">
                  <Settings className="w-6 h-6" />
                  Pjesët e Robotit
                </h2>

                {robotCategories.map(category => {
                  const items = ownedItems.filter(item => item.category === category);
                  const categoryName = {
                    'robot_head': '🔧 Koka',
                    'robot_body': '⚙️ Trupi',
                    'robot_arms': '💪 Krahët',
                    'robot_legs': '🦿 Këmbët'
                  }[category];

                  return (
                    <div key={category} className="mb-6">
                      <h3 className="font-bold text-lg mb-2">{categoryName}</h3>
                      {items.length === 0 ? (
                        <p className="text-gray-500 text-sm">Nuk ke pjesë të këtij lloji</p>
                      ) : (
                        <div className="space-y-2">
                          {items.map(item => {
                            const isEquipped = equippedItems[category] === item.id;
                            return (
                              <button
                                key={item.id}
                                onClick={() => handleEquipItem(item)}
                                className={`w-full p-3 rounded-lg text-left transition-all ${
                                  isEquipped
                                    ? 'bg-gradient-to-r from-green-400 to-blue-400 text-white font-bold'
                                    : 'bg-gray-100 hover:bg-gray-200'
                                }`}
                              >
                                <div className="flex items-center gap-2">
                                  <span className="text-2xl">{item.emoji || '🤖'}</span>
                                  <span className="text-sm">{item.name_sq}</span>
                                  {isEquipped && <span className="ml-auto">✓</span>}
                                </div>
                              </button>
                            );
                          })}
                        </div>
                      )}
                    </div>
                  );
                })}
              </CardContent>
            </Card>
          </div>

          {/* Center: Big Robot Display */}
          <div className="lg:col-span-1">
            <Card className="bg-gradient-to-br from-blue-100 to-purple-100 border-4 border-blue-300">
              <CardContent className="p-8 flex flex-col items-center justify-center min-h-[600px]">
                <div className="relative">
                  {/* Robot Image */}
                  <img 
                    src={getRobotImage()} 
                    alt="My Robot"
                    className="w-full max-w-md drop-shadow-2xl"
                  />
                  
                  {/* Sparkle effects */}
                  {equippedItems.robot_effect && (
                    <div className="absolute inset-0 pointer-events-none">
                      <div className="absolute top-0 left-1/2 -translate-x-1/2 text-6xl animate-bounce">
                        ⚡
                      </div>
                    </div>
                  )}
                </div>

                <div className="mt-6 text-center">
                  <h2 className="text-3xl font-bold text-gray-800">
                    Roboti Im i Fuqishëm! 💪
                  </h2>
                  <p className="text-gray-600 mt-2">
                    Personalizoje me pjesë nga dyqani!
                  </p>
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Right: Accessories & Effects */}
          <div className="lg:col-span-1">
            <Card className="bg-white/80 backdrop-blur">
              <CardContent className="p-6">
                <h2 className="text-2xl font-bold mb-4 flex items-center gap-2">
                  <Zap className="w-6 h-6" />
                  Aksesorë & Efekte
                </h2>

                {accessoryCategories.map(category => {
                  const items = ownedItems.filter(item => item.category === category);
                  const categoryName = {
                    'robot_accessory': '🎒 Aksesorë',
                    'robot_effect': '✨ Efekte Speciale'
                  }[category];

                  return (
                    <div key={category} className="mb-6">
                      <h3 className="font-bold text-lg mb-2">{categoryName}</h3>
                      {items.length === 0 ? (
                        <p className="text-gray-500 text-sm">Nuk ke {categoryName.toLowerCase()}</p>
                      ) : (
                        <div className="space-y-2">
                          {items.map(item => {
                            const isEquipped = equippedItems[category] === item.id;
                            return (
                              <button
                                key={item.id}
                                onClick={() => handleEquipItem(item)}
                                className={`w-full p-3 rounded-lg text-left transition-all ${
                                  isEquipped
                                    ? 'bg-gradient-to-r from-purple-400 to-pink-400 text-white font-bold'
                                    : 'bg-gray-100 hover:bg-gray-200'
                                }`}
                              >
                                <div className="flex items-center gap-2">
                                  <span className="text-2xl">{item.emoji || '✨'}</span>
                                  <span className="text-sm">{item.name_sq}</span>
                                  {isEquipped && <span className="ml-auto">✓</span>}
                                </div>
                              </button>
                            );
                          })}
                        </div>
                      )}
                    </div>
                  );
                })}

                {/* Call to Action */}
                <div className="mt-8 p-4 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg text-white text-center">
                  <p className="font-bold mb-2">Dëshiron më shumë pjesë?</p>
                  <button
                    onClick={() => navigate(`/avatar-shop?userId=${userId}`)}
                    className="bg-white text-blue-600 px-6 py-2 rounded-full font-bold hover:scale-105 transition-transform"
                  >
                    Shko te Dyqani 🛍️
                  </button>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </div>
  );
}
