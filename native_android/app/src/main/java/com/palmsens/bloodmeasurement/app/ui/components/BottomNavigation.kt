package com.palmsens.bloodmeasurement.app.ui.components

import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp
import androidx.navigation.NavHostController
import androidx.navigation.compose.currentBackStackEntryAsState
import com.palmsens.bloodmeasurement.app.data.ConnectionState
import com.palmsens.bloodmeasurement.app.util.Strings
import com.palmsens.bloodmeasurement.app.util.observeLanguage

sealed class BottomNavItem(
    val route: String,
    val icon: String,
    val labelProvider: () -> String
) {
    object Connection : BottomNavItem("device_list", "🔌", { Strings.navConnect() })
    object Measurement : BottomNavItem("measurement", "🔬", { Strings.navMeasurement() })
    object Graph : BottomNavItem("graph", "📈", { Strings.navGraph() })
    object Data : BottomNavItem("data", "💾", { Strings.navData() })
}

@Composable
fun BottomNavigationBar(
    navController: NavHostController,
    connectionState: ConnectionState
) {
    val navBackStackEntry by navController.currentBackStackEntryAsState()
    val currentRoute = navBackStackEntry?.destination?.route
    val currentLanguage = observeLanguage() // Observe language changes
    
    val items = listOf(
        BottomNavItem.Connection,
        BottomNavItem.Measurement,
        BottomNavItem.Graph,
        BottomNavItem.Data
    )
    
    NavigationBar(
        containerColor = MaterialTheme.colorScheme.surface,
        tonalElevation = NavigationBarDefaults.Elevation
    ) {
        items.forEach { item ->
            val selected = currentRoute == item.route
            
            NavigationBarItem(
                selected = selected,
                onClick = {
                    if (currentRoute != item.route) {
                        navController.navigate(item.route) {
                            // Pop up to the start destination and save state
                            popUpTo(navController.graph.startDestinationId) {
                                saveState = true
                            }
                            launchSingleTop = true
                            restoreState = true
                        }
                    }
                },
                icon = {
                    Text(
                        text = item.icon,
                        fontSize = 24.sp
                    )
                },
                label = {
                    Text(
                        text = item.labelProvider(), // Use dynamic label
                        fontSize = 11.sp,
                        fontWeight = if (selected) FontWeight.Bold else FontWeight.Normal
                    )
                },
                colors = NavigationBarItemDefaults.colors(
                    selectedIconColor = MaterialTheme.colorScheme.primary,
                    selectedTextColor = MaterialTheme.colorScheme.primary,
                    unselectedIconColor = MaterialTheme.colorScheme.onSurfaceVariant,
                    unselectedTextColor = MaterialTheme.colorScheme.onSurfaceVariant,
                    indicatorColor = MaterialTheme.colorScheme.primaryContainer
                ),
                enabled = when (item) {
                    BottomNavItem.Connection -> true
                    BottomNavItem.Measurement -> connectionState is ConnectionState.Connected
                    BottomNavItem.Graph -> connectionState is ConnectionState.Connected
                    BottomNavItem.Data -> true
                    else -> false
                }
            )
        }
    }
}
