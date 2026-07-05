# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_arm6_moveit_config_pkg1_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED arm6_moveit_config_pkg1_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(arm6_moveit_config_pkg1_FOUND FALSE)
  elseif(NOT arm6_moveit_config_pkg1_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(arm6_moveit_config_pkg1_FOUND FALSE)
  endif()
  return()
endif()
set(_arm6_moveit_config_pkg1_CONFIG_INCLUDED TRUE)

# output package information
if(NOT arm6_moveit_config_pkg1_FIND_QUIETLY)
  message(STATUS "Found arm6_moveit_config_pkg1: 0.3.0 (${arm6_moveit_config_pkg1_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'arm6_moveit_config_pkg1' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT ${arm6_moveit_config_pkg1_DEPRECATED_QUIET})
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(arm6_moveit_config_pkg1_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${arm6_moveit_config_pkg1_DIR}/${_extra}")
endforeach()
